// 参考文献の番号づけ（組み立てのときに変換する。記事の Markdown は書き換えない）
// ・「## 参考文献」の直後の箇条書きを、番号つきの一覧（ol.rd-refs、各項目に id="ref-番号"）にする。
// ・本文の「（Ziegler ら 2008, Ch. 8）」や「Stoller ら（2013）」の後ろに、小さな番号 <sup class="rd-cite"> を付ける。
//   文献は「筆頭著者の姓＋年」で一覧と照合する。
//   日本語の姓も使える：本文「（石野 1979, 8.1 節）」「石野（1979）」、一覧「石野栞. 『照射損傷』… (1979).」。
//   一覧の項目の先頭の漢字・かなの並び（姓＋名）が本文の姓で始まっていれば、同じ文献とみなす。
// ・番号はページ（＝章）ごとの通し番号で、本文で最初に引用された順。本文で引用されていない文献は一覧の後ろに元の順で並べる。
// ・一覧に見つからない引用は、組み立てのログに警告を出す（直すのは記事の側）。

const HEADING = '参考文献';
const SKIP_TAGS = new Set(['code', 'pre', 'script', 'style', 'a', 'sup', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'svg']);
const NAME = String.raw`[A-Z][\p{L}'’]+(?:[\-–][A-Z][\p{L}'’]+)*`; // Kinchin–Pease は 1 つの名前、SRIM-2013 は名前＋年にしない
const YEAR = String.raw`(?:19|20)\d{2}`;
// 括弧の中の引用：Ziegler ら 2008 / Stoller et al. 2013 / Ziegler と Biersack 1985 / Ziegler・Biersack 1985 / Ziegler 2008
const CITE_IN_PAREN = new RegExp(
	String.raw`(${NAME})(?:\s*(?:ら|et\s+al\.?)|\s*(?:と|・|and|&)\s*${NAME})?\s*(${YEAR})(?![\d–\-~〜])[a-z]?`, // 「Annual Report 2012–2013」のような年の範囲は引用にしない
	'gu',
);
// 日本語の姓（漢字・かな）。後ろの「ら」「ほか」は照合のときに外す
const JA = String.raw`[\p{sc=Han}\p{sc=Hiragana}\p{sc=Katakana}々ー]`;
const JA_IN_PAREN = new RegExp(String.raw`(${JA}+)\s*(${YEAR})(?![\d–\-~〜])[a-z]?`, 'gu');
const JA_BEFORE = new RegExp(String.raw`(${JA}+)\s*$`, 'u');
// 括弧の直前の著者名（「Stoller ら（2013）」の形）
const NAME_BEFORE = new RegExp(String.raw`(${NAME})(?:\s*(?:ら|et\s+al\.?)|\s*(?:と|・|and|&)\s*${NAME})?\s*$`, 'u');

const text = (n) => (n.type === 'text' ? n.value : (n.children || []).map(text).join(''));
const cls = (n) => {
	const c = n.properties?.className;
	return Array.isArray(c) ? c : typeof c === 'string' ? c.split(/\s+/) : [];
};

function refYear(s) {
	return s.match(new RegExp(String.raw`[(（](${YEAR})[a-z]?[)）]`))?.[1] ?? s.match(new RegExp(String.raw`\b(${YEAR})\b`))?.[1];
}
function refKey(s) {
	const surname = s.trim().match(new RegExp(`^${NAME}`, 'u'))?.[0];
	const year = refYear(s);
	return surname && year ? `${surname.toLowerCase()} ${year}` : null;
}
// 一覧の項目の先頭の漢字・かな（「石野栞」）
const jaHead = (s) => s.trim().match(new RegExp(`^${JA}+`, 'u'))?.[0] ?? null;
const stripRa = (run) => run.replace(/(ら|ほか)$/u, '');

// 「参考文献」の見出しと、その直後の箇条書きを探す（Starlight が見出しを div で包んでいても見つける）
function findRefs(node, parent) {
	if (node.type === 'element' && /^h[1-6]$/.test(node.tagName) && text(node).trim() === HEADING) {
		return { heading: node, parent };
	}
	for (const c of node.children || []) {
		const r = findRefs(c, node);
		if (r) return r;
	}
	return null;
}

function locateList(root) {
	const hit = findRefs(root, null);
	if (!hit) return null;
	let box = hit.heading;
	let parent = hit.parent;
	if (parent && parent !== root && parent.type === 'element' && parent.tagName === 'div' && parent.children.includes(box) && cls(parent).some((c) => c.includes('heading'))) {
		box = parent;
		parent = findParent(root, parent);
	}
	if (!parent) return null;
	const i = parent.children.indexOf(box);
	for (let j = i + 1; j < parent.children.length; j++) {
		const n = parent.children[j];
		if (n.type !== 'element') continue;
		return n.tagName === 'ul' || n.tagName === 'ol' ? { list: n } : null;
	}
	return null;
}

function findParent(node, target) {
	for (const c of node.children || []) {
		if (c === target) return node;
		const r = findParent(c, target);
		if (r) return r;
	}
	return null;
}

// 参考文献の一覧の「doi:10.…」を doi.org へのリンクに、「ISBN 978-…」を Amazon の書籍ページへのリンクにする。
// amazonTag（アソシエイトのトラッキング ID）を渡すと、Amazon のリンクに tag を付ける。
const DOI_RE = /doi:\s*(10\.\d{4,9}\/[^\s<>"'、。]+)/gi;
const ISBN_RE = /ISBN[:：]?\s*((?:97[89][-\s]?)?(?:\d[-\s]?){9}[\dXx])/g;

function trimDoi(d) {
	d = d.replace(/[.,;:]+$/, '');
	while (d.endsWith(')') && (d.match(/\(/g) || []).length < (d.match(/\)/g) || []).length) d = d.slice(0, -1);
	return d;
}
function isbn10(raw) {
	const s = raw.replace(/[^\dXx]/g, '').toUpperCase();
	if (s.length === 10) return s;
	if (s.length !== 13 || !s.startsWith('978')) return null;
	const body = s.slice(3, 12);
	const sum = [...body].reduce((a, c, i) => a + Number(c) * (10 - i), 0);
	const chk = (11 - (sum % 11)) % 11;
	return body + (chk === 10 ? 'X' : String(chk));
}
function linkify(li, amazonTag) {
	const walk = (node) => {
		const kids = node.children;
		if (!kids) return;
		// 組み立ての途中で「doi」「:10」「.1016/…」のように細切れになった文字列をつなぐ
		for (let i = kids.length - 1; i > 0; i--) {
			if (kids[i].type === 'text' && kids[i - 1].type === 'text') {
				kids[i - 1] = { type: 'text', value: kids[i - 1].value + kids[i].value };
				kids.splice(i, 1);
			}
		}
		for (let i = 0; i < kids.length; i++) {
			const c = kids[i];
			if (c.type === 'element') { if (c.tagName !== 'a') walk(c); continue; }
			if (c.type !== 'text') continue;
			const hits = [];
			for (const m of c.value.matchAll(DOI_RE)) {
				const doi = trimDoi(m[1]);
				hits.push({ start: m.index, end: m.index + m[0].length - (m[1].length - doi.length), href: `https://doi.org/${doi}` });
			}
			for (const m of c.value.matchAll(ISBN_RE)) {
				const id = isbn10(m[1]);
				if (!id) continue;
				const href = `https://www.amazon.co.jp/dp/${id}${amazonTag ? `?tag=${encodeURIComponent(amazonTag)}` : ''}`;
				hits.push({ start: m.index, end: m.index + m[0].length, href, sponsored: Boolean(amazonTag) });
			}
			if (!hits.length) continue;
			hits.sort((a, b) => a.start - b.start);
			const parts = [];
			let last = 0;
			for (const h of hits) {
				if (h.start < last) continue;
				if (h.start > last) parts.push({ type: 'text', value: c.value.slice(last, h.start) });
				parts.push({
					type: 'element',
					tagName: 'a',
					properties: { href: h.href, rel: h.sponsored ? ['sponsored', 'noopener'] : ['noopener'] },
					children: [{ type: 'text', value: c.value.slice(h.start, h.end) }],
				});
				last = h.end;
			}
			if (last < c.value.length) parts.push({ type: 'text', value: c.value.slice(last) });
			kids.splice(i, 1, ...parts);
			i += parts.length - 1;
		}
	};
	walk(li);
}

export default function rehypeCitations(options = {}) {
	const amazonTag = options.amazonTag || '';
	return (tree, file) => {
		const found = locateList(tree);
		if (!found) return;
		const { list } = found;
		const items = list.children.filter((n) => n.type === 'element' && n.tagName === 'li');
		const byKey = new Map();
		const refs = items.map((li, i) => {
			const t = text(li);
			const r = { li, order: i, num: 0, key: refKey(t), ja: jaHead(t), year: refYear(t) };
			if (r.key && !byKey.has(r.key)) byKey.set(r.key, r);
			return r;
		});

		const cites = []; // 本文に入れた <sup> と、指す文献
		const unmatched = [];
		const where = (file?.path || '').replace(/.*src[\\/]content[\\/]docs[\\/]/, '');

		// 日本語の姓：本文の漢字・かなの並びの末尾 1〜4 字が、一覧の項目の先頭（姓＋名）の頭と一致する文献を探す（長い方から）
		const jaLookup = (run, year) => {
			for (const cand of new Set([stripRa(run), run])) {
				for (let len = Math.min(4, cand.length); len >= 1; len--) {
					const sur = cand.slice(-len);
					const r = refs.find((x) => x.ja && x.year === year && x.ja.startsWith(sur));
					if (r) return r;
				}
			}
			return null;
		};
		const looksLikeName = (run) => { const n = stripRa(run).length; return n >= 2 && n <= 4; };

		const supFor = (targets) => {
			const sup = { type: 'element', tagName: 'sup', properties: { className: ['rd-cite'] }, children: [] };
			cites.push({ sup, targets });
			return sup;
		};

		// 1 つの文字列を、文字列と <sup> の並びに分ける
		function splitText(value, before) {
			const out = [];
			let last = 0;
			const re = /（([^（）]*)）/g;
			let m;
			while ((m = re.exec(value))) {
				const inner = m[1];
				const targets = [];
				if (new RegExp(`^\\s*${YEAR}[a-z]?\\s*$`).test(inner)) {
					// 「Stoller ら（2013）」の形
					const head = before + value.slice(0, m.index);
					const year = inner.trim().slice(0, 4);
					const name = head.match(NAME_BEFORE)?.[1];
					const ja = name ? null : head.match(JA_BEFORE)?.[1];
					if (name) {
						const r = byKey.get(`${name.toLowerCase()} ${year}`);
						if (r) targets.push(r);
						else unmatched.push(`${name} （${inner.trim()}）`);
					} else if (ja) {
						const r = jaLookup(ja, year);
						if (r) targets.push(r);
						else if (looksLikeName(ja)) unmatched.push(`${ja}（${inner.trim()}）`);
					}
				} else {
					for (const c of inner.matchAll(CITE_IN_PAREN)) {
						const r = byKey.get(`${c[1].toLowerCase()} ${c[2]}`);
						if (r) { if (!targets.includes(r)) targets.push(r); }
						else unmatched.push(c[0]);
					}
					for (const c of inner.matchAll(JA_IN_PAREN)) {
						const r = jaLookup(c[1], c[2]);
						if (r) { if (!targets.includes(r)) targets.push(r); continue; }
						// 名前らしい並び（2〜4 字）の後に年があり、その後が区切りか終わりのときだけ、見つからない引用として知らせる
						const next = inner.slice(c.index + c[0].length).trimStart()[0];
						if (looksLikeName(c[1]) && (next === undefined || ',、;；'.includes(next))) unmatched.push(c[0]);
					}
				}
				if (!targets.length) continue;
				const end = m.index + m[0].length;
				out.push({ type: 'text', value: value.slice(last, end) });
				out.push(supFor(targets));
				last = end;
			}
			if (!out.length) return null;
			if (last < value.length) out.push({ type: 'text', value: value.slice(last) });
			return out;
		}

		function walk(node) {
			if (node === list) return;
			const kids = node.children;
			if (!kids) return;
			let before = '';
			for (let i = 0; i < kids.length; i++) {
				const c = kids[i];
				if (c.type === 'text') {
					const parts = splitText(c.value, before);
					before = (before + c.value).slice(-80);
					if (parts) { kids.splice(i, 1, ...parts); i += parts.length - 1; }
				} else if (c.type === 'element') {
					if (!SKIP_TAGS.has(c.tagName) && !cls(c).some((k) => k.startsWith('katex') || k.startsWith('math') || k === 'expressive-code')) walk(c);
					before = (before + text(c)).slice(-80);
				}
			}
		}
		walk(tree);

		// 番号：本文で最初に出た順、残りは一覧の順
		let n = 0;
		for (const { targets } of cites) for (const r of targets) if (!r.num) r.num = ++n;
		for (const r of refs) if (!r.num) r.num = ++n;

		for (const { sup, targets } of cites) {
			targets.sort((a, b) => a.num - b.num).forEach((r, i) => {
				if (i) sup.children.push({ type: 'text', value: ',' });
				sup.children.push({
					type: 'element',
					tagName: 'a',
					properties: { href: `#ref-${r.num}`, dataRef: String(r.num), ariaLabel: `文献 ${r.num}` },
					children: [{ type: 'text', value: String(r.num) }],
				});
			});
		}

		for (const r of refs) linkify(r.li, amazonTag);
		list.tagName = 'ol';
		list.properties = { ...(list.properties || {}), className: [...cls(list), 'rd-refs'] };
		const sorted = [...refs].sort((a, b) => a.num - b.num);
		for (const r of sorted) r.li.properties = { ...(r.li.properties || {}), id: `ref-${r.num}` };
		const others = list.children.filter((c) => !(c.type === 'element' && c.tagName === 'li'));
		list.children = [...sorted.map((r) => r.li), ...others.filter((c) => c.type !== 'text' || c.value.trim())];

		if (unmatched.length) {
			console.warn(`[rehype-citations] ${where}: 参考文献に見つからない引用 → ${[...new Set(unmatched)].join(' / ')}`);
		}
		const noKey = refs.filter((r) => !r.key && !(r.ja && r.year)).length;
		if (noKey) console.warn(`[rehype-citations] ${where}: 著者と年を読み取れない文献が ${noKey} 件（本文からは番号で参照できない）`);
	};
}
