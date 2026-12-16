// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';
import remarkMath from 'remark-math';
import rehypeKatex from 'rehype-katex';

// GitHub Pages では DOCS_SITE / DOCS_BASE を Actions から渡す
export default defineConfig({
	site: process.env.DOCS_SITE,
	base: process.env.DOCS_BASE ?? '/',
	markdown: { remarkPlugins: [remarkMath], rehypePlugins: [rehypeKatex] },
	integrations: [
		starlight({
			title: { ja: 'はじめての照射損傷 ― 金属とセラミックス', en: "Basics of Radiation Damage in Solids: Metals and Ceramics — A Beginner's Guide" },
			editLink: { baseUrl: 'https://github.com/taichi-miya/radiation-damage-basics/edit/main/' },
			defaultLocale: 'root',
			locales: {
				root: { label: '日本語', lang: 'ja' },
				en: { label: 'English', lang: 'en' },
			},
			components: { Footer: './src/components/Footer.astro' },
			customCss: ['katex/dist/katex.min.css', '@fontsource/biz-udpgothic/400.css', '@fontsource/biz-udpgothic/700.css', '@fontsource/zen-old-mincho/600.css', './src/styles/custom.css'],
			sidebar: [
				{ label: 'はじめに', translations: { en: 'Introduction' }, items: [{ autogenerate: { directory: 'intro' } }] },
				{ label: '第Ⅰ部 照射損傷の基礎', translations: { en: 'Part I Fundamentals' }, items: [{ autogenerate: { directory: 'basics' } }] },
				{ label: '第Ⅱ部 SRIM/TRIM 日本語マニュアル', translations: { en: 'Part II SRIM/TRIM manual' }, items: [{ autogenerate: { directory: 'srim' } }] },
				{ label: '第Ⅲ部 セラミックスの照射効果', translations: { en: 'Part III Ceramics' }, items: [{ autogenerate: { directory: 'ceramics' } }] },
				{ label: '付録', translations: { en: 'Appendix' }, items: [{ autogenerate: { directory: 'appendix' } }] },
			],
		}),
	],
});
