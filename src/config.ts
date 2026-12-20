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

/** Contato: só WhatsApp, com um clique. */
export const CONTATO = {
  /** WhatsApp só com números, com país e DDD. */
  whatsapp: '5519988822112',
  /** Mensagem que já aparece escrita quando a pessoa abre o WhatsApp pelo site. */
  mensagemWhatsapp: 'Olá! Conheci o Opifício pelo site e gostaria de conversar sobre um projeto.',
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
    nome: 'Josué Rios',
    papel: 'Software, impressão 3D, dispositivos eletrônicos e escrita',
    apresentacao: 'Fundador do Opifício, está concluindo a graduação em Ciência da Computação e cursa Engenharia Mecânica, ambas na UNIP, e é formado em Mecânica pelo SENAI. Essa formação lhe permite projetar um aparelho por inteiro, da estrutura ao programa que o faz funcionar, e por isso responde no estúdio pelo Codex, pelo Forma, pelo Machina e pelo Verbum, acompanhando cada projeto desde o estudo do problema até os últimos testes.',
    foto: '',
  },
  {
    nome: 'Nicoly Cristine',
    papel: 'Design de interiores e impressão 3D',
    apresentacao: 'Formada em Design de Interiores pela Unicesumar, cursa Arquitetura e Urbanismo na UNIP e traz para os projetos um olhar formado também pelo desenho, pela pintura e pela escultura. No Opifício, responde pelo Atrium, projetando os ambientes que o cliente poderá conhecer antes da obra, e divide com Josué a responsabilidade pelo Forma, em que modela as peças que serão impressas.',
    foto: '',
  },
  {
    nome: 'Joel Rios',
    papel: 'Design gráfico',
    apresentacao: 'Estuda Publicidade e Propaganda no UNASP e encontrou no desenho a sua maneira de dar forma às ideias. No Opifício, responde pelo Signum, criando as identidades visuais e as peças gráficas, e dedica-se a compreender a história de cada cliente até encontrar as formas, as cores e as letras que a representem com clareza.',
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
    frase: 'Desenvolvemos sistemas, aplicativos e automações a partir do modo como cada cliente trabalha, e por isso estudamos a sua rotina antes de escrever a primeira linha de código e acompanhamos o programa em uso até que ele cumpra com exatidão o seu propósito.',
    chamada: 'Pedir orçamento',
  },
  {
    id: 'forma',
    nome: 'Forma',
    descritivo: 'impressão 3D',
    frase: 'Modelamos e imprimimos protótipos, peças sob medida e peças de reposição que já não se encontram à venda, partindo de um desenho, de algumas medidas ou da própria peça quebrada, e chegamos a um objeto preciso, resistente e pronto para ser usado.',
    chamada: 'Pedir orçamento',
  },
  {
    id: 'machina',
    nome: 'Machina',
    descritivo: 'dispositivos eletrônicos',
    frase: 'Criamos dispositivos eletrônicos com software próprio e conduzimos o projeto por inteiro, passando pelo circuito, pela programação e pela montagem, o que nos permite entregar um aparelho coerente em cada detalhe e feito para a função que o cliente lhe destinou.',
    chamada: 'Pedir orçamento',
  },
  {
    id: 'verbum',
    nome: 'Verbum',
    descritivo: 'escrita',
    frase: 'Escrevemos textos para sites, manuais, apresentações e materiais institucionais, e nos dedicamos a compreender cada assunto a fundo antes de redigir, porque é desse conhecimento que nasce uma escrita clara, elegante e agradável de ler.',
    chamada: 'Pedir orçamento',
  },
  {
    id: 'signum',
    nome: 'Signum',
    descritivo: 'design gráfico',
    frase: 'Desenhamos identidades visuais e peças gráficas para empresas e profissionais, buscando em cada história os traços que a distinguem, para então lhes dar uma forma que o público reconheça e guarde na memória.',
    chamada: 'Pedir orçamento',
  },
  {
    id: 'atrium',
    nome: 'Atrium',
    descritivo: 'design de interiores',
    frase: 'Projetamos os interiores de casas, escritórios e lojas, e estudamos as medidas, a luz e os hábitos de quem ocupará cada ambiente antes de definir os móveis, os materiais e as cores, até alcançar um espaço belo, confortável e adequado ao uso que terá.',
    chamada: 'Pedir orçamento',
  },
];

/** "Op. 0007" → "0007". */
export const numeroDeObra = (n: number) => String(n).padStart(4, '0');
