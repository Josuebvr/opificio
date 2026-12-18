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

/** Contato: só WhatsApp, com um clique. */
export const CONTATO = {
  /** WhatsApp só com números, com país e DDD. */
  whatsapp: '5519988822112',
  /** Mensagem que já aparece escrita quando a pessoa abre o WhatsApp pelo site. */
  mensagemWhatsapp: 'Olá! Vim pelo site do Opifício e gostaria de conversar sobre um projeto.',
};

/** Link do WhatsApp com a mensagem já escrita (por padrão, a de CONTATO). */
export const linkWhatsapp = (mensagem: string = CONTATO.mensagemWhatsapp) =>
  `https://wa.me/${CONTATO.whatsapp}?text=${encodeURIComponent(mensagem)}`;

/**
 * Equipe, na página Estúdio. Texto entre colchetes aparece como marcador "[a definir]".
 * `foto`: caminho de uma imagem em public/ (ex.: '/equipe/nome.jpg'); vazio = sem foto.
 */
export const EQUIPE: { nome: string; papel: string; apresentacao: string; foto: string }[] = [
  {
    nome: '[Nome]',
    papel: '[Função no estúdio]',
    apresentacao: '[Apresentação: formação, o que faz no Opifício e o que gosta de construir.]',
    foto: '',
  },
];

/**
 * Selos (linhas de trabalho). Propostos, não finais.
 * Em aberto: latim puro ou latim + descritivo. Para testar só o latim, mude para `false`.
 */
export const MOSTRAR_DESCRITIVO_DOS_SELOS = true;

export type Selo = {
  id: string;
  nome: string;
  descritivo: string;
  /** Frase da "porta" na página inicial. Aceita HTML simples. */
  frase: string;
  /** Texto do link que leva ao formulário com este assunto já escolhido. */
  chamada: string;
};

export const SELOS: Selo[] = [
  {
    id: 'codex',
    nome: 'Codex',
    descritivo: 'software sob medida',
    frase: 'Sistemas, aplicativos e automações desenvolvidos para a necessidade de cada cliente.',
    chamada: 'Pedir orçamento',
  },
  {
    id: 'forma',
    nome: 'Forma',
    descritivo: 'impressão 3D',
    frase: 'Protótipos, peças de reposição e peças sob medida impressas em 3D.',
    chamada: 'Pedir orçamento',
  },
  {
    id: 'machina',
    nome: 'Machina',
    descritivo: 'dispositivos eletrônicos',
    frase: 'Dispositivos eletrônicos com software próprio, do projeto do circuito ao acabamento.',
    chamada: 'Pedir orçamento',
  },
  {
    id: 'verbum',
    nome: 'Verbum',
    descritivo: 'escrita',
    frase: 'Textos para sites, manuais, apresentações e materiais institucionais.',
    chamada: 'Pedir orçamento',
  },
  {
    id: 'signum',
    nome: 'Signum',
    descritivo: 'design e marketing',
    frase: 'Identidade visual, peças gráficas e comunicação para empresas e profissionais.',
    chamada: 'Pedir orçamento',
  },
];

/** "Op. 0007" → "0007". */
export const numeroDeObra = (n: number) => String(n).padStart(4, '0');
