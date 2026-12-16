// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';
import remarkMath from 'remark-math';
import rehypeKatex from 'rehype-katex';
import rehypeCitations from './src/plugins/rehype-citations.mjs';
import rehypeMathHeadings from './src/plugins/rehype-math-headings.mjs';
import { rehypeHeadingIds } from '@astrojs/markdown-remark';

// GitHub Pages では DOCS_SITE / DOCS_BASE を Actions から渡す
export default defineConfig({
	site: process.env.DOCS_SITE,
	base: process.env.DOCS_BASE ?? '/',
	markdown: { remarkPlugins: [remarkMath], rehypePlugins: [rehypeKatex, rehypeCitations, rehypeHeadingIds, rehypeMathHeadings] },
	integrations: [
		starlight({
			title: 'はじめての照射損傷 ― 金属とセラミックス',
			defaultLocale: 'root',
			locales: { root: { label: '日本語', lang: 'ja' } },
			components: {
				Footer: './src/components/Footer.astro',
				Header: './src/components/Header.astro',
				SiteTitle: './src/components/SiteTitle.astro',
				ThemeSelect: './src/components/ThemeSelect.astro',
				Pagination: './src/components/Pagination.astro',
			},
			customCss: ['katex/dist/katex.min.css', '@fontsource/noto-sans-jp/400.css', '@fontsource/noto-sans-jp/700.css', './src/styles/custom.css'],
			// 目次は、今いるページの部だけを開いておく（collapsed: true でも現在の部は Starlight が開く）。はじめには1ページなので開いたまま
			sidebar: [
				{ label: 'はじめに', items: [{ autogenerate: { directory: 'intro' } }] },
				{ label: '第Ⅰ部 照射損傷の基礎', collapsed: true, items: [{ autogenerate: { directory: 'basics' } }] },
				{ label: '第Ⅱ部 SRIM/TRIM 日本語マニュアル', collapsed: true, items: [{ autogenerate: { directory: 'srim' } }] },
				{ label: '第Ⅲ部 セラミックスの照射効果', collapsed: true, items: [
					{ slug: 'ceramics/01-ceramics-specific' },
					{ label: '現象別', items: [{ autogenerate: { directory: 'ceramics/phenomena' } }] },
					{ label: '材料別', items: [{ autogenerate: { directory: 'ceramics/materials' } }] },
					{ label: '用途', items: [{ autogenerate: { directory: 'ceramics/applications' } }] },
				] },
				{ label: '第Ⅳ部 照射実験の方法', collapsed: true, items: [
					{ label: '加速器とビーム', items: [{ autogenerate: { directory: 'experiments/accelerators' } }] },
					{ label: '照射の実際', items: [{ autogenerate: { directory: 'experiments/practice' } }] },
					{ label: '施設と中性子照射', items: [{ autogenerate: { directory: 'experiments/facilities' } }] },
					{ label: '照射後の試験', items: [{ autogenerate: { directory: 'experiments/testing' } }] },
				] },
				{ label: '付録', collapsed: true, items: [{ autogenerate: { directory: 'appendix' } }] },
			],
		}),
	],
});
