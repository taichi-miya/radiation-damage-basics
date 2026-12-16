import { defineCollection } from 'astro:content';
import { z } from 'astro/zod';
import { docsLoader } from '@astrojs/starlight/loaders';
import { docsSchema } from '@astrojs/starlight/schema';

export const collections = {
	docs: defineCollection({
		loader: docsLoader(),
		schema: docsSchema({
			extend: z.object({
				// 執筆の段階: stub=空 / draft=NotebookLM下書き / review=Claude検証済 / done=本人確認済
				status: z.enum(['stub', 'draft', 'review', 'done']).default('stub'),
				// 出典（DOI か ISBN）。draft 以上では1件以上必須（scripts/check_pages.py）
				sources: z.array(z.string()).default([]),
				// SRIM Studio から「詳しく読む」で飛ぶときの鍵
				app_keys: z.array(z.string()).default([]),
			}),
		}),
	}),
};
