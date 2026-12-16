// 見出しに数式（$E_d$ など）があると、Astro が目次用に集める見出しの文字に KaTeX の MathML・元の TeX・表示用の HTML が
// 全部つながって入り、右の目次やスマホの「目次」の表示が「EdE_dEd」のように崩れる。
// Astro の rehypeHeadingIds のあとで、数式の部分を元の TeX から作った「E_d」の形に置き換えた文字で、見出しの一覧を直す。
// astro.config.mjs では rehypeHeadingIds のすぐあとに置く。

const cls = (n) => {
	const c = n.properties?.className;
	return Array.isArray(c) ? c : typeof c === 'string' ? c.split(/\s+/) : [];
};
const textOf = (n) => (n.type === 'text' ? n.value : (n.children || []).map(textOf).join(''));

// \mathrm{d} → d、{ } と \ を外す。添字の _ と ^ は本文の書き方（E_d）に合わせて残す
function plainTex(tex) {
	return tex
		.replace(/\\(?:mathrm|mathit|mathbf|text|textrm|operatorname)\s*\{([^{}]*)\}/g, '$1')
		.replace(/\\([a-zA-Z]+)/g, '$1')
		.replace(/[{}]/g, '')
		.replace(/\s+/g, ' ')
		.trim();
}

function headingText(node) {
	if (node.type === 'text') return node.value;
	if (node.type !== 'element') return '';
	if (cls(node).includes('katex')) {
		let tex = '';
		const find = (n) => {
			if (n.type === 'element' && n.tagName === 'annotation') tex = textOf(n);
			else (n.children || []).forEach(find);
		};
		find(node);
		return tex ? plainTex(tex) : textOf(node);
	}
	return (node.children || []).map(headingText).join('');
}

export default function rehypeMathHeadings() {
	return (tree, file) => {
		const headings = file.data?.astro?.headings;
		if (!headings?.length) return;
		const visit = (node) => {
			if (node.type === 'element' && /^h[1-6]$/.test(node.tagName)) {
				const hasMath = (function has(n) { return cls(n).includes('katex') || (n.children || []).some(has); })(node);
				if (hasMath) {
					const h = headings.find((x) => x.slug === node.properties?.id);
					if (h) h.text = headingText(node).replace(/\s+/g, ' ').trim();
				}
				return;
			}
			(node.children || []).forEach(visit);
		};
		visit(tree);
	};
}
