import { mix, mixP, P, rad } from "./corpo";
import { agachamento, flexao, flexaoJoelho, flexaoSofa, prancha } from "./exercicios";
import { Humor, Musculo, PoseLado, T } from "./Nina";

/** Biblioteca de exercícios. pose(t, l): t = 0 a 1 dentro da repetição; l = 0/1 alterna o lado a cada repetição. */
export type Exercicio = {
  nome: string; pose?: (t: number, l: number) => PoseLado; frente?: (t: number) => { braco: number; abre: number; pulo?: number; item?: "garrafa" };
  x: number; e: number; ac: Musculo[]; sofa?: "frente" | "tras"; parede?: number; ciclo?: number; humor?: Humor; parado?: boolean;
};
const soma = (a: P, b: P): P => [a[0] + b[0], a[1] + b[1]];
const pol = (o: P, r: number, g: number): P => [o[0] + r * Math.cos(rad(g)), o[1] - r * Math.sin(rad(g))]; // graus matemáticos: 90 = para cima
const ombro = (q: P, tr: number): P => pol(q, T - 18, tr);
const troca = (p: PoseLado, l: number): PoseLado => l ? { ...p, tornozelo: p.tornozeloL ?? p.tornozelo, tornozeloL: p.tornozelo, pe: p.peL ?? p.pe, peL: p.pe, mao: p.maoL ?? p.mao, maoL: p.mao } : p;
const pe0: P = [0, -26];
const solta = (q: P, tr: number, x = 14): P => soma(ombro(q, tr), [x, 212]);

const emPe = (): PoseLado => ({ tornozelo: pe0, pe: 0, quadril: [0, -350], tronco: 90, mao: solta([0, -350], 90) });
const marcha = (t: number, l: number): PoseLado => {
  const q: P = [0, -350], o = ombro(q, 90);
  return troca({ ...emPe(), tornozelo: mixP(pe0, [96, -196], t), pe: mix(0, 14, t), tornozeloL: [12, -30], peL: 0, mao: soma(o, [mix(14, -70, t), mix(212, 150, t)]), maoL: soma(o, [mix(14, 120, t), mix(212, 60, t)]), cotovelo: 1, cotoveloL: 1 }, l);
};
const caminhar = (t: number, l: number): PoseLado => {
  const q: P = [0, -338], o = ombro(q, 86);
  return troca({ quadril: q, tronco: 86, tornozelo: [mix(-110, 120, t), mix(-38, -28, t) - 46 * Math.sin(Math.PI * t)], pe: mix(34, -12, t), tornozeloL: [mix(120, -110, t), -28], peL: mix(0, 26, t), mao: soma(o, [mix(96, -80, t), 180]), maoL: soma(o, [mix(-80, 96, t), 180]), cotovelo: 1 }, l);
};
const afundo = (t: number, passo = 150): PoseLado => ({ quadril: [0, mix(-312, -186, t)], tronco: 86, tornozelo: [passo, -26], pe: 0, tornozeloL: [-passo - 12, -62], peL: 58, mao: [40, mix(-312, -186, t) - 26], cotovelo: 1 });
const afundoTras = (t: number, l: number): PoseLado => troca({ quadril: mixP([0, -350], [-70, -206], t), tronco: mix(90, 80, t), tornozelo: pe0, pe: 0, tornozeloL: mixP([12, -30], [-256, -62], t), peL: mix(0, 58, t), mao: soma(mixP([0, -350], [-70, -206], t), [64, -60]), maoL: soma(mixP([0, -350], [-70, -206], t), [76, -66]) }, l);
const ponteBase = (a: number): PoseLado => ({ quadril: [196 * Math.cos(rad(a)), -52 - 196 * Math.sin(rad(a))], tronco: 180 + a, pescoco: -a, tornozelo: [372, -26], pe: 0, mao: [196, -20], cotovelo: -1 });
const ponte = (t: number): PoseLado => ponteBase(mix(0, 31, t));
const ponteUni = (t: number): PoseLado => { const p = ponteBase(mix(2, 29, t)); return { ...p, tornozeloL: pol(p.quadril, 322, 30), peL: -60 }; };
const abdominal = (t: number): PoseLado => { const q: P = [200, -54], tr = mix(180, 146, t); return { quadril: q, tronco: tr, pescoco: mix(0, -8, t), tornozelo: [392, -26], pe: 0, mao: mixP([250, -130], [318, -196], t), cotovelo: -1 }; };
const infra = (t: number): PoseLado => { const q: P = [200, -54], b = mix(82, 12, t); return { quadril: q, tronco: 180, pescoco: -8, tornozelo: pol(q, 322, b), pe: -78 - b + 8, mao: [196, -20], cotovelo: -1 }; };
const mesa = (q: P): P => soma(q, [128, -176]);
const inseto = (t: number, l: number): PoseLado => { const q: P = [200, -54], o = ombro(q, 180); return troca({ quadril: q, tronco: 180, tornozelo: mixP(mesa(q), soma(q, [318, -34]), t), pe: -60, tornozeloL: soma(mesa(q), [10, -6]), peL: -60, mao: soma(o, [16, -212]), maoL: mixP(soma(o, [24, -212]), soma(o, [-196, -70]), t) }, l); };
const bicicleta = (t: number, l: number): PoseLado => { const q: P = [200, -54]; return troca({ quadril: q, tronco: 150, pescoco: -6, tornozelo: mixP(soma(q, [300, -90]), soma(q, [110, -150]), t), pe: -50, tornozeloL: mixP(soma(q, [110, -150]), soma(q, [300, -90]), t), peL: -50, mao: [70, -212], maoL: [80, -216], cotovelo: 1 }, l); };
const pranchaAnte = (q = 0): PoseLado => { const tor: P = [0, -60], a = mix(8.5, 18, q), h = pol(tor, 326, q < 0 ? 1 : a); const tr = q < 0 ? 22 : mix(8.5, -10, q); const o = ombro(h, tr); return { tornozelo: tor, pe: 66, quadril: h, tronco: tr, mao: [o[0] + 100, -20], cotovelo: 1, cabeca: -14 }; };
const toqueOmbro = (t: number, l: number): PoseLado => { const p = prancha(0); const o = ombro(p.quadril, p.tronco); return troca({ ...p, maoL: p.mao, mao: mixP(p.mao, soma(o, [30, 40]), t) }, l); };
const escalador = (t: number, l: number): PoseLado => { const p = prancha(0); return troca({ ...p, tornozelo: mixP([0, -60], [300, -58], t), tornozeloL: [14, -62], peL: 62, pe: mix(62, 40, t) }, l); };
const apoio4 = (): PoseLado => ({ quadril: [0, -200], tronco: 7, tornozelo: [-158, -34], pe: 84, mao: [186, -16], cabeca: -14, cotovelo: 1 });
const passaro = (t: number): PoseLado => { const p = apoio4(), o = ombro(p.quadril, 7); return { ...p, tornozeloL: mixP([-150, -36], [-318, -216], t), peL: mix(84, 92, t), mao: mixP([186, -16], soma(o, [208, 30]), t), maoL: [200, -18], cabeca: -24 }; };
const coice = (t: number): PoseLado => { const p = apoio4(); return { ...p, tornozelo: mixP([-158, -34], [-176, -366], t), pe: mix(84, 176, t), tornozeloL: [-150, -36], peL: 84 }; };
const superman = (t: number): PoseLado => { const q: P = [326, -54], tr = mix(0, 15, t); return { quadril: q, tronco: tr, tornozelo: [4, mix(-44, -104, t)], pe: mix(92, 104, t), mao: mixP(soma(q, [30, 10]), soma(q, [-8, -44]), t), cabeca: -10, cotovelo: 1 }; };
const panturrilha = (t: number): PoseLado => ({ quadril: [6 * t, -350 - 40 * t], tronco: 90, tornozelo: [8 * t, -26 - 40 * t], pe: 34 * t, mao: solta([6 * t, -350 - 40 * t], 90) });
const cadeirinha = (): PoseLado => ({ quadril: [-164, -196], tronco: 90, tornozelo: pe0, pe: 0, mao: [-36, -236], cotovelo: 1 });
const sentarLevantar = (t: number): PoseLado => { const tr = 90 - 34 * Math.sin(Math.PI * Math.min(1, t * 1.02)), q: P = [mix(0, -196, t), mix(-350, -218, t)]; const o = ombro(q, tr); return { quadril: q, tronco: tr, tornozelo: pe0, pe: 0, mao: soma(o, [mix(20, 150, t), mix(210, 130, t)]), cotovelo: 1 }; };
const tricepsSofa = (t: number): PoseLado => ({ quadril: [26, mix(-206, -96, t)], tronco: 94, tornozelo: [276, -26], pe: 0, mao: [-62, -184], cotovelo: 1 });
const dobradica = (t: number): PoseLado => { const q: P = [mix(0, -78, t), mix(-350, -330, t)], tr = mix(90, 26, t); return { quadril: q, tronco: tr, tornozelo: pe0, pe: 0, mao: soma(ombro(q, tr), [10, 208]), item: "mochila", cabeca: mix(0, -24, t) }; };
const remada = (t: number): PoseLado => { const q: P = [-70, -322], o = ombro(q, 34); return { quadril: q, tronco: 34, tornozelo: pe0, pe: 0, mao: mixP(soma(o, [8, 208]), soma(o, [-62, 82]), t), item: "mochila", cabeca: -18, cotovelo: 1 }; };
const rosca = (t: number, bal = 0): PoseLado => { const tr = 90 + bal * t, q: P = [0, -350], o = ombro(q, tr), c = soma(o, [4, 111]), a = mix(12, 148, t); return { quadril: q, tronco: tr, tornozelo: pe0, pe: 0, mao: [c[0] + 105 * Math.sin(rad(a)), c[1] + 105 * Math.cos(rad(a))], item: "garrafa", cotovelo: 1 }; };
const desenvolver = (t: number): PoseLado => { const q: P = [0, -350], o = ombro(q, 90); return { quadril: q, tronco: 90, tornozelo: pe0, pe: 0, mao: mixP(soma(o, [70, -18]), soma(o, [34, -208]), t), item: "garrafa", cotovelo: 1 }; };
const flexaoParede = (t: number): PoseLado => { const a = mix(79, 68, t), q = pol(pe0, 324, a); return { tornozelo: pe0, pe: 0, quadril: q, tronco: a, mao: [306, -500], cotovelo: 1 }; };
const equilibrio = (): PoseLado => ({ ...emPe(), tornozeloL: [-70, -196], peL: 60, mao: soma(ombro([0, -350], 90), [150, 120]), maoL: soma(ombro([0, -350], 90), [160, 100]) });
const crianca = (): PoseLado => ({ tornozelo: [0, -40], pe: 86, quadril: [34, -150], tronco: -8, pescoco: 4, mao: [452, -18], cabeca: 4, cotovelo: 1, joelho: -1 });
const flexorQuadril = (t: number): PoseLado => ({ quadril: [mix(-30, 14, t), -200], tronco: 92, tornozelo: [150, -26], pe: 0, tornozeloL: [-250, -38], peL: 84, mao: [60, -232], cotovelo: 1 });
const deitada = (): PoseLado => ({ quadril: [200, -54], tronco: 180, tornozelo: [522, -40], pe: -78, mao: [196, -20], cotovelo: -1 });
const sentada = (): PoseLado => ({ quadril: [-196, -218], tronco: 104, pescoco: -20, cabeca: 8, tornozelo: [10, -26], pe: 0, mao: [-78, -330], maoL: [-70, -322], cotovelo: 1, item: "celular" });
const errCalcanhar = (t: number): PoseLado => { const p = agachamento(t); return { ...p, quadril: [p.quadril[0] + 60 * t, p.quadril[1] - 14 * t], mao: [p.mao[0] + 60 * t, p.mao[1] - 14 * t], tornozelo: [4 * t, -26 - 44 * t], pe: 38 * t }; };
const errTronco = (t: number): PoseLado => { const p = agachamento(t), tr = mix(88, 18, t), q = p.quadril, o = ombro(q, tr); return { ...p, tronco: tr, mao: soma(o, [mix(34, 90, t), mix(206, 178, t)]), cabeca: 14 * t }; };

const elefante = (t: number, l: number): PoseLado => troca({ quadril: [mix(0, 14, t), -318], tronco: -32, pescoco: -6, tornozelo: [0, -26], pe: 0, tornozeloL: mixP([0, -28], [-58, -52], t), peL: mix(0, 34, t), mao: [214, -16], maoL: [232, -20], cotovelo: 1 }, l);
const sentadaBase = (): PoseLado => ({ quadril: [-196, -218], tronco: 90, tornozelo: [-22, -26], pe: 0, mao: [-150, -236], cotovelo: 1 });
const sentadaMarcha = (t: number, l: number): PoseLado => troca({ ...sentadaBase(), tornozelo: mixP([-22, -26], [-34, -136], t), pe: mix(0, 8, t), tornozeloL: [-12, -30], peL: 0, maoL: [-140, -240] }, l);
const sentadaEstica = (t: number, l: number): PoseLado => troca({ ...sentadaBase(), tornozelo: mixP([-22, -26], [126, -212], t), pe: mix(0, -70, t), tornozeloL: [-12, -30], peL: 0, maoL: [-140, -240] }, l);
const afundoSofa = (t: number): PoseLado => ({ quadril: [mix(24, -14, t), mix(-318, -204, t)], tronco: mix(88, 78, t), tornozelo: [96, -26], pe: 0, tornozeloL: [-206, -196], peL: 74, mao: [mix(90, 72, t), mix(-330, -226, t)], cotovelo: 1 });
const aviao = (t: number): PoseLado => { const q: P = [mix(0, -26, t), mix(-350, -344, t)], tr = mix(90, 14, t); return { quadril: q, tronco: tr, tornozelo: pe0, pe: 0, tornozeloL: mixP([12, -30], [-330, -352], t), peL: mix(0, 82, t), mao: soma(ombro(q, tr), [mix(14, 60, t), mix(212, 190, t)]), cabeca: mix(0, -30, t) }; };
const misto = (a: PoseLado, b: PoseLado, t: number): PoseLado => ({ quadril: mixP(a.quadril, b.quadril, t), tronco: mix(a.tronco, b.tronco, t), tornozelo: mixP(a.tornozelo, b.tornozelo, t), pe: mix(a.pe, b.pe, t), mao: mixP(a.mao, b.mao, t), cabeca: mix(a.cabeca ?? 0, b.cabeca ?? 0, t), cotovelo: 1 });
const agachadaMao: PoseLado = { quadril: [170, -190], tronco: 18, tornozelo: [286, -36], pe: 24, mao: [498, -16], cabeca: -20, cotovelo: 1 };
const burpee = (t: number): PoseLado => { const pe = { ...emPe(), quadril: [286, -350] as P, tornozelo: [286, -26] as P, mao: solta([286, -350], 90) }; return t < 0.5 ? misto(pe, agachadaMao, t * 2) : misto(agachadaMao, prancha(0), t * 2 - 1); };
const panturrilhaUni = (t: number): PoseLado => ({ ...panturrilha(t), tornozeloL: [-84 + 6 * t, -190 - 40 * t], peL: 60, mao: [148, -490 - 40 * t], maoL: solta([6 * t, -350 - 40 * t], 90) });
const tesoura = (t: number, l: number): PoseLado => { const q: P = [200, -54]; return troca({ quadril: q, tronco: 180, pescoco: -8, tornozelo: pol(q, 322, mix(14, 44, t)), pe: -92, tornozeloL: pol(q, 322, mix(44, 14, t)), peL: -92, mao: [196, -20], cotovelo: -1 }, l); };
const naParede = (): PoseLado => ({ ...emPe(), tornozelo: [18, -26], mao: solta([0, -350], 90, 20) });

const F: Musculo[] = ["triceps", "peito"], A: Musculo[] = ["quadriceps", "gluteo"], B: Musculo[] = ["abdomen"];
export const EX: Record<string, Exercicio> = {
  emPe: { nome: "EM PÉ", pose: emPe, x: 540, e: 1.02, ac: [], parado: true, humor: "feliz" },
  flexao: { nome: "FLEXÃO", pose: flexao, x: 110, e: 1.2, ac: F },
  flexaoJoelho: { nome: "FLEXÃO DE JOELHOS", pose: flexaoJoelho, x: 70, e: 1.2, ac: F },
  flexaoSofa: { nome: "FLEXÃO NO SOFÁ", pose: flexaoSofa, x: 70, e: 1.14, ac: F, sofa: "frente" },
  flexaoParede: { nome: "FLEXÃO NA PAREDE", pose: flexaoParede, x: 400, e: 1.04, ac: F, parede: 324 },
  flexaoCabeca: { nome: "CABEÇA CAÍDA", pose: (t) => ({ ...flexao(t * 0.75), pescoco: -34, cabeca: 14 }), x: 110, e: 1.2, ac: [], humor: "forca" },
  agachamento: { nome: "AGACHAMENTO", pose: agachamento, x: 560, e: 1.02, ac: A },
  agachamentoCurto: { nome: "DESCIDA CURTA", pose: (t) => agachamento(t * 0.34), x: 560, e: 1.02, ac: [] },
  errCalcanhar: { nome: "CALCANHAR NO AR", pose: errCalcanhar, x: 560, e: 1.02, ac: [], humor: "susto" },
  errTronco: { nome: "TRONCO CAÍDO", pose: errTronco, x: 520, e: 1.02, ac: [], humor: "susto" },
  agachaSegura: { nome: "AGACHA E SEGURA", pose: () => agachamento(1), x: 560, e: 1.02, ac: A, parado: true, humor: "forca" },
  sentarLevantar: { nome: "SENTAR E LEVANTAR", pose: sentarLevantar, x: 640, e: 1.0, ac: A, sofa: "tras", ciclo: 76 },
  sentada: { nome: "NO SOFÁ", pose: sentada, x: 640, e: 1.0, ac: [], sofa: "tras", parado: true, humor: "feliz" },
  cadeirinha: { nome: "CADEIRINHA", pose: cadeirinha, x: 620, e: 1.04, ac: ["quadriceps"], parede: -226, parado: true, humor: "forca" },
  afundo: { nome: "AFUNDO", pose: (t) => afundo(t), x: 540, e: 1.02, ac: A },
  afundoCurto: { nome: "PASSO CURTO", pose: (t) => afundo(t * 0.8, 62), x: 540, e: 1.02, ac: [], humor: "susto" },
  afundoTras: { nome: "AFUNDO PARA TRÁS", pose: afundoTras, x: 620, e: 1.02, ac: A },
  ponte: { nome: "PONTE DE GLÚTEO", pose: ponte, x: 370, e: 1.22, ac: ["gluteo", "posterior"] },
  ponteUni: { nome: "PONTE COM UMA PERNA", pose: ponteUni, x: 345, e: 1.18, ac: ["gluteo", "posterior"] },
  abdominal: { nome: "ABDOMINAL CURTO", pose: abdominal, x: 370, e: 1.22, ac: B },
  infra: { nome: "ELEVAÇÃO DE PERNAS", pose: infra, x: 270, e: 1.16, ac: B, ciclo: 80 },
  inseto: { nome: "INSETO MORTO", pose: inseto, x: 355, e: 1.18, ac: B, ciclo: 80 },
  bicicleta: { nome: "BICICLETA", pose: bicicleta, x: 280, e: 1.2, ac: B, ciclo: 64 },
  prancha: { nome: "PRANCHA", pose: () => pranchaAnte(0), x: 110, e: 1.16, ac: B, parado: true, humor: "forca" },
  pranchaCaida: { nome: "QUADRIL CAÍDO", pose: () => pranchaAnte(-1), x: 110, e: 1.16, ac: [], parado: true, humor: "susto" },
  pranchaMorro: { nome: "BUMBUM NO ALTO", pose: () => pranchaAnte(1), x: 120, e: 1.16, ac: [], parado: true, humor: "susto" },
  pranchaAlta: { nome: "PRANCHA ALTA", pose: () => prancha(0), x: 110, e: 1.2, ac: ["abdomen", "ombro"], parado: true, humor: "foco" },
  toqueOmbro: { nome: "TOQUE NO OMBRO", pose: toqueOmbro, x: 110, e: 1.2, ac: ["abdomen", "ombro"], ciclo: 44 },
  escalador: { nome: "ESCALADOR", pose: escalador, x: 110, e: 1.2, ac: ["abdomen", "quadriceps"], ciclo: 26 },
  passaro: { nome: "QUATRO APOIOS", pose: passaro, x: 500, e: 1.14, ac: ["costas", "gluteo"], ciclo: 84 },
  coice: { nome: "COICE DE GLÚTEO", pose: coice, x: 500, e: 1.2, ac: ["gluteo"] },
  superman: { nome: "SUPER-HERÓI", pose: superman, x: 130, e: 1.1, ac: ["costas", "gluteo"], ciclo: 76 },
  panturrilha: { nome: "PONTA DO PÉ", pose: panturrilha, x: 540, e: 1.02, ac: ["panturrilha"] },
  tricepsSofa: { nome: "TRÍCEPS NO SOFÁ", pose: tricepsSofa, x: 480, e: 1.18, ac: ["triceps"], sofa: "tras" },
  dobradica: { nome: "TERRA COM MOCHILA", pose: dobradica, x: 540, e: 1.02, ac: ["posterior", "gluteo"], ciclo: 72 },
  remada: { nome: "REMADA COM MOCHILA", pose: remada, x: 520, e: 1.04, ac: ["costas", "biceps"] },
  rosca: { nome: "ROSCA COM GARRAFA", pose: (t) => rosca(t), x: 520, e: 1.04, ac: ["biceps"] },
  roscaBalanco: { nome: "BALANÇANDO", pose: (t) => rosca(t, 16), x: 560, e: 1.04, ac: [], humor: "susto" },
  desenvolver: { nome: "EMPURRAR PARA CIMA", pose: desenvolver, x: 520, e: 0.98, ac: ["ombro", "triceps"] },
  marcha: { nome: "MARCHA", pose: marcha, x: 540, e: 1.02, ac: ["quadriceps", "abdomen"], ciclo: 34, humor: "feliz" },
  joelhoAlto: { nome: "JOELHO ALTO", pose: marcha, x: 540, e: 1.02, ac: ["quadriceps", "abdomen"], ciclo: 20 },
  caminhar: { nome: "CAMINHAR", pose: caminhar, x: 540, e: 1.02, ac: [], ciclo: 24, humor: "feliz" },
  equilibrio: { nome: "EQUILÍBRIO", pose: equilibrio, x: 520, e: 1.02, ac: ["panturrilha", "gluteo"], parado: true },
  crianca: { nome: "POSTURA DA CRIANÇA", pose: crianca, x: 270, e: 1.25, ac: ["costas"], parado: true, humor: "pisca" },
  flexorQuadril: { nome: "ALONGAR O QUADRIL", pose: flexorQuadril, x: 560, e: 1.14, ac: ["quadriceps"], ciclo: 120 },
  deitada: { nome: "DESCANSO", pose: deitada, x: 290, e: 1.16, ac: [], parado: true, humor: "pisca" },
  elefante: { nome: "ELEFANTE", pose: elefante, x: 470, e: 1.12, ac: ["posterior", "costas"], ciclo: 60 },
  sentadaMarcha: { nome: "MARCHA SENTADA", pose: sentadaMarcha, x: 640, e: 1.0, ac: ["quadriceps", "abdomen"], sofa: "tras", ciclo: 44, humor: "feliz" },
  sentadaEstica: { nome: "ESTICAR A PERNA", pose: sentadaEstica, x: 640, e: 1.0, ac: ["quadriceps"], sofa: "tras", ciclo: 66 },
  afundoSofa: { nome: "AFUNDO NO SOFÁ", pose: afundoSofa, x: 600, e: 1.0, ac: A, sofa: "tras", ciclo: 70 },
  aviao: { nome: "AVIÃO", pose: aviao, x: 540, e: 1.02, ac: ["posterior", "gluteo"], ciclo: 84 },
  burpee: { nome: "BURPEE SEM PULO", pose: burpee, x: 200, e: 1.0, ac: ["quadriceps", "peito", "abdomen"], ciclo: 96 },
  panturrilhaUni: { nome: "UM PÉ POR VEZ", pose: panturrilhaUni, x: 540, e: 1.02, ac: ["panturrilha"], parede: 150 },
  panturrilhaCurta: { nome: "QUICANDO", pose: (t) => panturrilha(t * 0.4), x: 540, e: 1.02, ac: [], ciclo: 16, humor: "susto" },
  tesoura: { nome: "TESOURA", pose: tesoura, x: 270, e: 1.16, ac: B, ciclo: 36 },
  ponteCurta: { nome: "SUBIDA CURTA", pose: (t) => ponteBase(mix(0, 11, t)), x: 370, e: 1.22, ac: [], humor: "susto", ciclo: 30 },
  abdominalPescoco: { nome: "PUXA O PESCOÇO", pose: (t) => ({ ...abdominal(t * 0.6), pescoco: mix(0, -46, t), mao: mixP([-104, -96], [-84, -222], t), cotovelo: 1 }), x: 370, e: 1.22, ac: [], humor: "susto", ciclo: 34 },
  agachaPulsa: { nome: "AGACHA E PULSA", pose: (t) => agachamento(mix(0.72, 1, t)), x: 560, e: 1.02, ac: A, ciclo: 24, humor: "forca" },
  naParede: { nome: "NA PAREDE", pose: naParede, x: 480, e: 1.02, ac: ["abdomen"], parede: -72, parado: true, humor: "foco" },
  polichinelo: { nome: "POLICHINELO", frente: (t) => ({ braco: mix(14, 158, t), abre: mix(0, 92, t), pulo: Math.sin(Math.PI * t) * 26 }), x: 540, e: 0.98, ac: [], ciclo: 24 },
  lateral: { nome: "ELEVAÇÃO LATERAL", frente: (t) => ({ braco: mix(12, 84, t), abre: 8, item: "garrafa" }), x: 540, e: 1.0, ac: ["ombro"] },
};

/** Exercício alto (em pé): o texto precisa ficar todo acima da cabeça */
export const alto = (ex: string) => { const x = EX[ex]; if (!x.pose) return true; const p = x.pose(0, 0); return p.quadril[1] - T * Math.sin(rad(p.tronco)) < -380; };
