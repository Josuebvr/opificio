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
    resumo: 'Este site foi concebido para reunir em um só lugar o trabalho do Opifício, e por isso apresenta os nossos serviços e guarda o catálogo das obras entregues. As letras do nome e os algarismos que numeram as obras pertencem a uma fonte desenhada para a marca, e dão a estas páginas a mesma assinatura que acompanhará tudo o que ainda vamos construir.',
  },
];

/** Obras reais, da mais recente para a mais antiga. */
export const obrasPublicadas = () =>
  OBRAS.filter((o) => !o.exemplo).sort((a, b) => b.numero - a.numero);

/** Número da próxima obra: o maior número real + 1 (exemplos não contam). */
export const proximaObra = () =>
  obrasPublicadas().reduce((maior, o) => Math.max(maior, o.numero), 0) + 1;
