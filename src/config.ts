/**
 * Tudo o que ainda está em aberto no BRIEF (marca/BRIEF.md) fica aqui, num lugar só.
 * Campo vazio = o site mostra um marcador "[a definir]" em vez de inventar o dado.
 */
import brand from '../marca/brand.json';

/** Nome visível, sempre com acento. */
export const NOME = brand.name;

/**
 * Lema. Para trocar, mude `slogan.principal` em marca/brand.json
 * (a alternativa registrada lá é "Do ofício à obra").
 */
export const LEMA = brand.slogan.principal;

/** Origem de cada lema candidato; aparece na página Estúdio quando existe. */
const ORIGENS_DO_LEMA: Record<string, { autor: string; verso: string; obra: string; trecho: string }> = {
  'Engenho e arte': {
    autor: 'Camões',
    verso: 'Se a tanto me ajudar o engenho e arte',
    obra: 'Os Lusíadas',
    trecho: 'canto I, estrofe 2',
  },
};
export const ORIGEM_DO_LEMA = ORIGENS_DO_LEMA[LEMA];

/** Contato. Deixe vazio enquanto não houver; o site mostra o marcador. */
export const CONTATO = {
  email: '',
  /** Endereço que recebe o POST do formulário (Formspree, Netlify Forms, um backend próprio...). */
  formulario: '',
};

/**
 * Selos (linhas de trabalho). Propostos, não finais.
 * Em aberto: latim puro ou latim + descritivo. Para testar só o latim, mude para `false`.
 */
export const MOSTRAR_DESCRITIVO_DOS_SELOS = true;

export type Selo = {
  id: string;
  nome: string;
  descritivo: string;
  /** Frase da "porta" na página inicial. Aceita HTML simples (ex.: <i lang="la"> para latim). */
  frase: string;
  /** Texto do link que leva ao formulário com este assunto já escolhido. */
  chamada: string;
};

export const SELOS_EM_DESTAQUE: Selo[] = [
  {
    id: 'codex',
    nome: 'Codex',
    descritivo: 'software sob medida',
    frase: 'Software escrito para o seu problema, e não para um parecido: sistemas, aplicativos, automações. Código <i lang="la">ad hoc</i>, no sentido original: feito para isto.',
    chamada: 'Encomendar um software',
  },
  {
    id: 'forma',
    nome: 'Forma',
    descritivo: 'impressão 3D',
    frase: 'Peças impressas em 3D, do protótipo à peça de reposição que saiu de linha antes de quebrar.',
    chamada: 'Encomendar uma peça',
  },
  {
    id: 'machina',
    nome: 'Machina',
    descritivo: 'dispositivos eletrônicos',
    frase: 'Aparelhos eletrônicos com programa próprio, do circuito à caixa. Sem nenhum <i lang="la">deus ex machina</i>: tudo ali tem explicação.',
    chamada: 'Encomendar um aparelho',
  },
];

export const SELOS_TAMBEM: Selo[] = [
  {
    id: 'verbum',
    nome: 'Verbum',
    descritivo: 'escrita',
    frase: 'Textos que dizem o que precisam dizer: páginas, manuais, apresentações. <i lang="la">Verba volant</i>, dizem; os nossos, de preferência, ficam.',
    chamada: 'Encomendar um texto',
  },
  {
    id: 'materia',
    nome: 'Materia',
    descritivo: 'couro e madeira',
    frase: 'Objetos de couro e de madeira feitos à mão, na medida do uso. Em latim, <i lang="la">materia</i> queria dizer justamente madeira.',
    chamada: 'Encomendar um objeto',
  },
  {
    id: 'pictura',
    nome: 'Pictura',
    descritivo: 'pintura',
    frase: 'Pintura por encomenda, no tamanho e no tema que você escolher, com tinta de verdade e pincel de verdade.',
    chamada: 'Encomendar uma pintura',
  },
  {
    id: 'signum',
    nome: 'Signum',
    descritivo: 'design e marketing',
    frase: 'Identidade visual, peças gráficas e divulgação, sem jargão de agência. <i lang="la">Signum</i> é sinal: o que faz alguém reconhecer você de longe.',
    chamada: 'Encomendar design',
  },
];

/** Todos os selos, na ordem em que aparecem no site. */
export const SELOS: Selo[] = [...SELOS_EM_DESTAQUE, ...SELOS_TAMBEM];

/** "Op. 0007" → "0007". */
export const numeroDeObra = (n: number) => String(n).padStart(4, '0');
