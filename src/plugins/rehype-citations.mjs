// 参考文献の番号づけ（組み立てのときに変換する。記事の Markdown は書き換えない）
// ・「## 参考文献」の直後の箇条書きを、番号つきの一覧（ol.rd-refs、各項目に id="ref-番号"）にする。
// ・本文の「（Ziegler ら 2008, Ch. 8）」や「Stoller ら（2013）」の後ろに、小さな番号 <sup class="rd-cite"> を付ける。
//   文献は「筆頭著者の姓＋年」で一覧と照合する。
// ・番号はページ（＝章）ごとの通し番号で、本文で最初に引用された順。本文で引用されていない文献は一覧の後ろに元の順で並べる。
// ・一覧に見つからない引用は、組み立てのログに警告を出す（直すのは記事の側）。

const HEADING = '参考文献';
const SKIP_TAGS = new Set(['code', 'pre', 'script', 'style', 'a', 'sup', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'svg']);
const NAME = String.raw`[A-Z][\p{L}'’]+(?:[\-–][A-Z][\p{L}'’]+)*`; // Kinchin–Pease は 1 つの名前、SRIM-2013 は名前＋年にしない
const YEAR = String.raw`(?:19|20)\d{2}`;
// 括弧の中の引用：Ziegler ら 2008 / Stoller et al. 2013 / Ziegler と Biersack 1985 / Ziegler・Biersack 1985 / Ziegler 2008
const CITE_IN_PAREN = new RegExp(
	String.raw`(${NAME})(?:\s*(?:ら|et\s+al\.?)|\s*(?:と|・|and|&)\s*${NAME})?\s*(${YEAR})[a-z]?`,
	'gu',
);
// 括弧の直前の著者名（「Stoller ら（2013）」の形）
const NAME_BEFORE = new RegExp(String.raw`(${NAME})(?:\s*(?:ら|et\s+al\.?)|\s*(?:と|・|and|&)\s*${NAME})?\s*$`, 'u');

const text = (n) => (n.type === 'text' ? n.value : (n.children || []).map(text).join(''));
const cls = (n) => {
	const c = n.properties?.className;
	return Array.isArray(c) ? c : typeof c === 'string' ? c.split(/\s+/) : [];
};

function refKey(s) {
	const surname = s.trim().match(new RegExp(`^${NAME}`, 'u'))?.[0];
	const year = s.match(new RegExp(String.raw`[(（](${YEAR})[a-z]?[)）]`))?.[1] ?? s.match(new RegExp(String.raw`\b(${YEAR})\b`))?.[1];
	return surname && year ? `${surname.toLowerCase()} ${year}` : null;
}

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

export default function rehypeCitations() {
	return (tree, file) => {
		const found = locateList(tree);
		if (!found) return;
		const { list } = found;
		const items = list.children.filter((n) => n.type === 'element' && n.tagName === 'li');
		const byKey = new Map();
		const refs = items.map((li, i) => {
			const r = { li, order: i, num: 0, key: refKey(text(li)) };
			if (r.key && !byKey.has(r.key)) byKey.set(r.key, r);
			return r;
		});

		const cites = []; // 本文に入れた <sup> と、指す文献
		const unmatched = [];
		const where = (file?.path || '').replace(/.*src[\\/]content[\\/]docs[\\/]/, '');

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
					const name = (before + value.slice(0, m.index)).match(NAME_BEFORE)?.[1];
					if (name) {
						const r = byKey.get(`${name.toLowerCase()} ${inner.trim().slice(0, 4)}`);
						if (r) targets.push(r);
						else unmatched.push(`${name} （${inner.trim()}）`);
					}
				} else {
					for (const c of inner.matchAll(CITE_IN_PAREN)) {
						const r = byKey.get(`${c[1].toLowerCase()} ${c[2]}`);
						if (r) { if (!targets.includes(r)) targets.push(r); }
						else unmatched.push(c[0]);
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

		list.tagName = 'ol';
		list.properties = { ...(list.properties || {}), className: [...cls(list), 'rd-refs'] };
		const sorted = [...refs].sort((a, b) => a.num - b.num);
		for (const r of sorted) r.li.properties = { ...(r.li.properties || {}), id: `ref-${r.num}` };
		const others = list.children.filter((c) => !(c.type === 'element' && c.tagName === 'li'));
		list.children = [...sorted.map((r) => r.li), ...others.filter((c) => c.type !== 'text' || c.value.trim())];

		if (unmatched.length) {
			console.warn(`[rehype-citations] ${where}: 参考文献に見つからない引用 → ${[...new Set(unmatched)].join(' / ')}`);
		}
		const noKey = refs.filter((r) => !r.key).length;
		if (noKey) console.warn(`[rehype-citations] ${where}: 著者と年を読み取れない文献が ${noKey} 件（本文からは番号で参照できない）`);
	};
}
