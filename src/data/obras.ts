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
    titulo: 'O site do Opifício',
    selo: 'codex',
    ano: '2026',
    resumo: 'A casa do Opifício na internet: o que fazemos, o catálogo de obras e um botão para falar com a gente. Também foi a primeira obra a entrar no próprio catálogo, sem pedir licença.',
  },
];

/** Obras reais, da mais recente para a mais antiga. */
export const obrasPublicadas = () =>
  OBRAS.filter((o) => !o.exemplo).sort((a, b) => b.numero - a.numero);

/** Número da próxima obra: o maior número real + 1 (exemplos não contam). */
export const proximaObra = () =>
  obrasPublicadas().reduce((maior, o) => Math.max(maior, o.numero), 0) + 1;
