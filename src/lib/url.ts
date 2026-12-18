/**
 * Monta links internos respeitando o `base` do astro.config.mjs
 * ('/opificio' no GitHub Pages, '/' num domínio próprio). Use sempre: url('/obras/').
 */
const base = import.meta.env.BASE_URL.replace(/\/$/, '');

export const url = (caminho: string) => base + (caminho.startsWith('/') ? caminho : `/${caminho}`);

/** Compara caminhos ignorando a barra final. */
export const mesmoCaminho = (a: string, b: string) => a.replace(/\/$/, '') === b.replace(/\/$/, '');
