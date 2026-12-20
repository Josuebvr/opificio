/** Nome e ícone usados quando alguém põe o site na tela inicial do Android. */
import { NOME } from '../config';
import { url } from '../lib/url';

export const GET = () =>
  new Response(
    JSON.stringify({
      name: NOME,
      short_name: NOME,
      lang: 'pt-BR',
      start_url: url('/'),
      display: 'browser',
      background_color: '#F4F0E8',
      theme_color: '#F4F0E8',
      icons: [192, 512].map((lado) => ({ src: url(`/icone-${lado}.png`), sizes: `${lado}x${lado}`, type: 'image/png' })),
    }),
    { headers: { 'Content-Type': 'application/manifest+json' } },
  );
