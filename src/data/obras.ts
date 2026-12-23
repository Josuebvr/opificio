import type { ImageMetadata } from 'astro';
import { SELOS, numeroDeObra } from '../config';

/**
 * Catálogo de obras. Cada trabalho entregue recebe o próximo número, em ordem.
 *
 * Uma entrada com `exemplo: true` aparece marcada como provisória e não conta para o número
 * da próxima obra.
 */
export type Obra = {
  numero: number;
  titulo: string;
  /** ids dos selos em src/config.ts (codex, forma, machina...) ou texto livre; um ou mais. */
  selos: string[];
  ano: string;
  /** Quem fez a obra. */
  autor: string;
  resumo: string;
  /** Endereço da obra, quando ela está na internet; mostra o link "Visitar o site". */
  link?: string;
  /** Página própria da obra no site; mostra o link "Conhecer a obra". */
  pagina?: string;
  /** Obra ainda em construção: o catálogo a marca assim, e ela fica fora do carrossel. */
  andamento?: boolean;
  exemplo?: boolean;
};

export const OBRAS: Obra[] = [
  {
    numero: 1,
    titulo: 'O portfólio de Nicoly Cristine',
    selos: ['codex', 'signum'],
    ano: '2026',
    autor: 'Josué Rios',
    resumo: 'Este site reúne projetos de arquitetura e de interiores assinados por Nicoly Cristine, e dedica a cada um deles uma página própria, em que as imagens são acompanhadas pelo texto que explica a sua concepção. O desenho parte da Bauhaus, escola que aproximou a arte da arquitetura e do ofício, e por isso as páginas se organizam em formas geométricas, cores primárias e letras de grande presença, que conduzem o visitante pelos projetos e lhe apresentam, ao mesmo tempo, a formação e o percurso de sua autora.',
    link: 'https://nicolycjorge.github.io/portifolio/',
  },
  {
    numero: 2,
    titulo: 'O Robô de Sumô',
    selos: ['machina', 'forma', 'codex'],
    ano: '2026',
    autor: 'Josué Rios',
    resumo: 'O Robô Tanque foi construído pela equipe Target para o RoboQuest 2026, a competição de sumô de robôs da Universidade Paulista, e venceu a sua primeira partida. A estrutura e as esteiras foram impressas em 3D, e um ESP32 recebe pelo Wi-Fi os comandos do celular, com os quais o operador conduz cada esteira separadamente.',
    pagina: '/obras/0002/',
  },
  {
    numero: 3,
    titulo: 'Companheiro de Bolso',
    selos: ['machina', 'codex', 'forma'],
    ano: '2026',
    autor: 'Josué Rios',
    resumo: 'Este pequeno aparelho, com tela de papel eletrônico, grava pensamentos falados e os guarda por escrito, depois de transcrevê-los pela internet, e recebe de uma página as mensagens, as fotografias e as datas que devem aparecer na tela. O programa da placa foi escrito do início ao fim para ele, e a caixa que a protege foi impressa em 3D.',
    pagina: '/obras/0003/',
  },
  {
    numero: 4,
    titulo: 'Lubrisound',
    selos: ['codex'],
    ano: '2026',
    autor: 'Josué Rios',
    resumo: 'Este aplicativo para Android monta planos de lubrificação industrial a partir da fala. O técnico descreve em voz alta cada máquina, e o programa transcreve a descrição no próprio celular, sem internet, e a organiza em um plano que pode ser editado no computador e segue para o sistema de manutenção da empresa.',
    pagina: '/obras/0004/',
  },
  {
    numero: 5,
    titulo: 'Adegator',
    selos: ['codex'],
    ano: '2026',
    autor: 'Josué Rios',
    resumo: 'Este aplicativo para Android organiza uma adega de vinhos e ajuda a escolher a garrafa de cada ocasião. O rótulo fotografado é lido no próprio celular e conferido em uma base pública de vinhos guardada no aplicativo, e a escolha pode ficar a cargo do acaso ou de um breve questionário sobre a refeição, o tempo e o gosto do momento.',
    pagina: '/obras/0005/',
  },
  {
    numero: 6,
    titulo: 'A fonte do Opifício',
    selos: ['signum'],
    ano: '2026',
    autor: 'Josué Rios',
    resumo: 'O nome do Opifício já era escrito com letras desenhadas para ele, e foi a partir dessas letras que se desenhou o restante do alfabeto, com os acentos da língua portuguesa e os sinais de pontuação. É com esta fonte que se compõem todos os textos deste site e os números que identificam cada obra do catálogo.',
    pagina: '/obras/0006/',
  },
  {
    numero: 9,
    titulo: 'Nicoleção',
    selos: ['codex'],
    ano: '2026',
    autor: 'Josué Rios',
    resumo: 'Este aplicativo para Android reúne as referências de arquitetura colecionadas por Nicoly Cristine, das fotografias de escadas, janelas e revestimentos às ideias para a casa, às plantas, aos estudos e às anotações, e guarda tudo no próprio celular, com uma cópia na nuvem. As fichas podem ser escritas pela voz, e o desenho retoma a linguagem da Bauhaus que já distinguia o portfólio dela, a Op. 0001.',
    pagina: '/obras/0009/',
  },
  {
    numero: 8,
    titulo: 'Medidor NAS',
    selos: ['machina', 'forma', 'codex'],
    ano: '2026',
    autor: 'Josué Rios',
    resumo: 'Este medidor, ainda em construção, avalia a limpeza de óleos hidráulicos e lubrificantes pela contagem das partículas que eles carregam, e foi concebido para fazê-lo com peças acessíveis e pelo mesmo método que as normas do setor adotam. O óleo atravessa uma membrana, um microscópio fotografa as partículas que nela ficaram retidas, e um programa as conta e mede até chegar à classe de limpeza definida pela norma NAS 1638.',
    andamento: true,
  },
  {
    numero: 7,
    titulo: 'O site do Opifício',
    selos: ['codex'],
    ano: '2026',
    autor: 'Josué Rios',
    resumo: 'Este site foi concebido para reunir em um só lugar o trabalho do Opifício, e por isso apresenta os nossos serviços e guarda o catálogo das obras entregues. As letras do nome e os algarismos que numeram as obras pertencem a uma fonte desenhada para a marca, e dão a estas páginas a mesma assinatura que acompanhará tudo o que ainda vamos construir.',
  },
];

/** Capas 3:2, em src/obras/<número>/capa.webp, geradas por marca/capas/gerar.py. */
const capas = import.meta.glob<ImageMetadata>('../obras/*/capa.webp', { eager: true, import: 'default' });

export const capaDaObra = (o: Obra): ImageMetadata | undefined => capas[`../obras/${numeroDeObra(o.numero)}/capa.webp`];

export const ancoraDaObra = (o: Obra) => `op-${numeroDeObra(o.numero)}`;

/** Nomes dos selos da obra: "Machina, Forma, Codex". */
export const selosDaObra = (o: Obra) =>
  o.selos.map((id) => SELOS.find((s) => s.id === id)?.nome ?? id).join(', ');

/** Obras reais, da mais recente para a mais antiga. */
export const obrasPublicadas = () =>
  OBRAS.filter((o) => !o.exemplo).sort((a, b) => b.numero - a.numero);

/** Número da próxima obra: o maior número real + 1 (exemplos não contam). */
export const proximaObra = () =>
  obrasPublicadas().reduce((maior, o) => Math.max(maior, o.numero), 0) + 1;
