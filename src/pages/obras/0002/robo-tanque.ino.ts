import codigo from '../../../obras/0002/robo-tanque.ino?raw';

/** O código do robô como arquivo para baixar (o mesmo que a página mostra). */
export const GET = () => new Response(codigo, { headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
