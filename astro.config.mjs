// @ts-check
import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

// Publicado no GitHub Pages em https://josuebvr.github.io/opificio/.
// Com domínio próprio (ex.: opificio.com.br), troque `site` pelo domínio e `base` por '/'.
export default defineConfig({
  site: 'https://josuebvr.github.io',
  base: '/opificio',
  integrations: [sitemap()],
});
