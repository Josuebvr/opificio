/**
 * Catálogo de obras. Cada trabalho entregue recebe o próximo número, em ordem.
 *
 * As três entradas abaixo são EXEMPLOS de formato (`exemplo: true`): aparecem marcadas
 * como provisórias e não contam para o número da próxima obra. Troque pelos trabalhos reais.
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
    numero: 1,
    titulo: '[Título da obra]',
    selo: '[Selo]',
    ano: '[Ano]',
    resumo: '[Uma ou duas frases: o que foi feito e para quem.]',
    exemplo: true,
  },
  {
    numero: 2,
    titulo: '[Título da obra]',
    selo: '[Selo]',
    ano: '[Ano]',
    resumo: '[Uma ou duas frases: o que foi feito e para quem.]',
    exemplo: true,
  },
  {
    numero: 3,
    titulo: '[Título da obra]',
    selo: '[Selo]',
    ano: '[Ano]',
    resumo: '[Uma ou duas frases: o que foi feito e para quem.]',
    exemplo: true,
  },
];

/** Obras reais, da mais recente para a mais antiga. */
export const obrasPublicadas = () =>
  OBRAS.filter((o) => !o.exemplo).sort((a, b) => b.numero - a.numero);

/** Número da próxima obra: o maior número real + 1 (exemplos não contam). */
export const proximaObra = () =>
  obrasPublicadas().reduce((maior, o) => Math.max(maior, o.numero), 0) + 1;
