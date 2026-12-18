/**
 * Catálogo de obras. Cada trabalho entregue recebe o próximo número, em ordem.
 *
 * Uma entrada com `exemplo: true` aparece marcada como provisória e não conta para o número
 * da próxima obra. As obras 0001 a 0005 ainda não foram cadastradas.
 */
export type Obra = {
  numero: number;
  titulo: string;
  /** id de um selo em src/config.ts (codex, forma, machina...) ou texto livre. */
  selo: string;
  ano: string;
  resumo: string;
  exemplo?: boolean;
};

export const OBRAS: Obra[] = [
  {
    numero: 6,
    titulo: 'Este site',
    selo: 'codex',
    ano: '2026',
    resumo: 'O site que você está lendo, com catálogo numerado, tema claro e escuro e o monograma na aba do navegador. Sim, é uma obra que se cataloga a si mesma.',
  },
];

/** Obras reais, da mais recente para a mais antiga. */
export const obrasPublicadas = () =>
  OBRAS.filter((o) => !o.exemplo).sort((a, b) => b.numero - a.numero);

/** Número da próxima obra: o maior número real + 1 (exemplos não contam). */
export const proximaObra = () =>
  obrasPublicadas().reduce((maior, o) => Math.max(maior, o.numero), 0) + 1;
