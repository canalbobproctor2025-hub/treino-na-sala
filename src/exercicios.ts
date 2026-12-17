import { dobra, mix, P, rad } from "./corpo";
import { PoseLado, T } from "./Nina";

/** t = 0 (posição inicial) a 1 (fim do movimento). Retorna a pose de lado; x=0 fica nos pés. */
const suave = (t: number) => t * t * (3 - 2 * t);

/** Repetição: desce devagar, pausa curta, sobe mais rápido */
export const repeticao = (f: number, total = 60) => {
  const k = (f % total) / total;
  if (k < 0.5) return suave(k / 0.5);
  if (k < 0.6) return 1;
  if (k < 0.9) return 1 - suave((k - 0.6) / 0.3);
  return 0;
};

export const flexao = (t: number): PoseLado => {
  const ang = mix(18.6, 5.6, t), perna = 326;
  const tor: P = [0, -60];
  return { tornozelo: tor, pe: 62, quadril: [tor[0] + perna * Math.cos(rad(ang)), tor[1] - perna * Math.sin(rad(ang))], tronco: ang, mao: [498, -16], cabeca: mix(-26, -42, t), cotovelo: 1 };
};

export const agachamento = (t: number): PoseLado => {
  const tr = mix(88, 60, t);
  const q: P = [mix(-4, -128, t), mix(-350, -186, t)];
  const o: P = [q[0] + T * Math.cos(rad(tr)), q[1] - T * Math.sin(rad(tr))];
  return { tornozelo: [0, -26], pe: 0, quadril: q, tronco: tr, mao: [o[0] + mix(40, 204, t), o[1] + mix(206, 6, t)], cabeca: mix(0, -22, t) };
};

/** Flexão com as mãos no assento do sofá (assento a 165 do chão, começando em x≈400) */
export const flexaoSofa = (t: number): PoseLado => {
  const ang = mix(36.5, 21.5, t), tor: P = [0, -60];
  return { tornozelo: tor, pe: 48, quadril: [tor[0] + 326 * Math.cos(rad(ang)), tor[1] - 326 * Math.sin(rad(ang))], tronco: ang, mao: [452, -182], cabeca: mix(-18, -30, t), cotovelo: 1 };
};

/** Flexão com os joelhos no chão. O joelho fica em x=160 para a mão cair no mesmo lugar da flexão completa */
export const flexaoJoelho = (t: number): PoseLado => {
  const ang = mix(31, 10, t), j: P = [160, -36];
  return { tornozelo: [j[0] - 156, j[1] - 36], pe: 80, quadril: [j[0] + 168 * Math.cos(rad(ang)), j[1] - 168 * Math.sin(rad(ang))], tronco: ang, mao: [498, -16], cabeca: mix(-24, -40, t), cotovelo: 1 };
};

/** Prancha alta com o quadril caído (erro) ou alinhado. q = 0 alinhado, 1 caído */
export const prancha = (q: number): PoseLado => {
  const tor: P = [0, -60], s: P = [mix(498, 484, q), -228];
  const { meio } = dobra(tor, s, 326, T, 1);
  const tronco = (Math.atan2(-(s[1] - meio[1]), s[0] - meio[0]) * 180) / Math.PI;
  return { tornozelo: tor, pe: 62, quadril: meio, tronco, mao: [498, -16], cabeca: -26 - q * 10, cotovelo: 1 };
};
