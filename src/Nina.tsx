import React from "react";
import { Aceso, capsula, dobra, P, rad } from "./corpo";
import { C } from "./tema";

/** Nina, a treinadora da página. Origem (0,0) = chão. Altura em pé ≈ 760. */
export type Humor = "feliz" | "forca" | "susto" | "foco" | "pisca";
export type Musculo = "triceps" | "biceps" | "ombro" | "peito" | "abdomen" | "gluteo" | "quadriceps" | "posterior" | "panturrilha" | "costas";
export const T = 200, COXA = 168, CANELA = 160, BRACO = 112, ANTE = 106;

const Cachos: React.FC<{ x: number; y: number; r: number }> = ({ x, y, r }) => (
  <g transform={`translate(${x} ${y})`}>
    {[0, 45, 90, 135, 180, 225, 270, 315].map((g) => <circle key={g} cx={Math.cos(rad(g)) * r * 0.66} cy={Math.sin(rad(g)) * r * 0.66} r={r * 0.46} fill={C.cabelo} />)}
    <circle r={r * 0.75} fill="url(#cabelo)" />
    {[-0.35, 0.1].map((k) => <path key={k} d={`M${-r * 0.5} ${r * k} q${r * 0.25} ${-r * 0.35} ${r * 0.5} 0 t${r * 0.45} ${-r * 0.1}`} stroke={C.cabeloLuz} strokeWidth={r * 0.1} fill="none" strokeLinecap="round" />)}
  </g>
);

const Olho: React.FC<{ x: number; y: number; w: number; humor: Humor; f: number; olhar: number }> = ({ x, y, w, humor, f, olhar }) => {
  if (humor === "forca") return <path d={`M${x - w} ${y - 8} L${x + w * 0.7} ${y} L${x - w} ${y + 8}`} stroke={C.escuro} strokeWidth={7} fill="none" strokeLinecap="round" strokeLinejoin="round" transform={olhar < 0 ? `rotate(180 ${x} ${y})` : undefined} />;
  if (humor === "pisca" || f % 96 > 91) return <path d={`M${x - w} ${y} Q${x} ${y - w * 1.1} ${x + w} ${y}`} stroke={C.escuro} strokeWidth={7} fill="none" strokeLinecap="round" />;
  const h = humor === "susto" ? w * 1.5 : w * 1.3;
  return (
    <g>
      <ellipse cx={x} cy={y} rx={w} ry={h} fill="#fff" />
      <ellipse cx={x + olhar * 3} cy={y + 2} rx={w * 0.62} ry={h * (humor === "susto" ? 0.5 : 0.72)} fill={C.escuro} />
      <circle cx={x + olhar * 3 + w * 0.2} cy={y - h * 0.28} r={w * 0.24} fill="#fff" />
      <path d={`M${x - w - 2} ${y - h * 0.5} Q${x} ${y - h * 1.35} ${x + w + 2} ${y - h * 0.5}`} stroke={C.escuro} strokeWidth={6} fill="none" strokeLinecap="round" />
    </g>
  );
};
const Boca: React.FC<{ x: number; y: number; w: number; humor: Humor; fala?: number }> = ({ x, y, w, humor, fala = 0 }) => {
  if (fala > 0.12 || humor === "susto") { const h = humor === "susto" ? w * 0.75 : w * 0.95 * fala; return <ellipse cx={x} cy={y + 4} rx={w * 0.62} ry={Math.max(4, h)} fill="#7A1230" />; }
  if (humor === "forca") return <g><rect x={x - w} y={y - 8} width={w * 2} height={18} rx={8} fill="#fff" stroke={C.escuro} strokeWidth={5} /><path d={`M${x} ${y - 8} v18`} stroke={C.escuro} strokeWidth={3} /></g>;
  if (humor === "foco") return <path d={`M${x - w * 0.8} ${y} Q${x} ${y + 8} ${x + w * 0.8} ${y - 2}`} stroke="#7A1230" strokeWidth={7} fill="none" strokeLinecap="round" />;
  return <path d={`M${x - w} ${y - 6} Q${x} ${y + w * 1.3} ${x + w} ${y - 6} Z`} fill="#fff" stroke="#7A1230" strokeWidth={5} strokeLinejoin="round" />;
};

const CabecaLado: React.FC<{ humor: Humor; f: number; fala?: number }> = ({ humor, f, fala }) => (
  <g>
    <Cachos x={-42} y={-96} r={50} />
    <path d="M-70 0 C-74 -62 -30 -84 8 -82 C52 -80 72 -48 70 -14 C70 -2 78 6 82 16 C84 24 74 26 70 28 C70 52 54 72 22 74 C-30 76 -66 50 -70 0 Z" fill="url(#pele)" />
    <path d="M-72 30 C-92 -50 -46 -92 6 -90 C44 -88 66 -66 70 -42 C40 -52 12 -50 -8 -38 C-22 -20 -26 4 -34 30 C-44 44 -62 46 -72 30 Z" fill="url(#cabelo)" />
    <path d="M-80 -22 C-40 -56 30 -74 72 -46 L70 -22 C30 -46 -34 -30 -76 4 Z" fill={C.lima} stroke={C.limaEscuro} strokeWidth={3} />
    <circle cx={-24} cy={14} r={15} fill={C.pele} /><circle cx={-24} cy={34} r={6} fill={C.lima} />
    <Olho x={24} y={2} w={11} humor={humor} f={f} olhar={1} /><Olho x={56} y={2} w={9} humor={humor} f={f} olhar={1} />
    <path d="M10 -20 Q24 -28 36 -20 M48 -20 Q58 -27 66 -19" stroke={C.cabelo} strokeWidth={7} fill="none" strokeLinecap="round" />
    <ellipse cx={14} cy={30} rx={11} ry={7} fill={C.coral} opacity={0.35} />
    <Boca x={44} y={44} w={15} humor={humor} fala={fala} />
  </g>
);

const Tenis: React.FC<{ p: P; ang: number; far?: boolean }> = ({ p, ang, far }) => (
  <g transform={`translate(${p[0]} ${p[1]}) rotate(${ang})`}>
    <path d="M-24 -14 C-24 -26 20 -26 24 -12 C40 -4 66 -2 68 14 L-28 14 Z" fill={far ? "#D8D3E6" : "#fff"} />
    <path d="M-30 12 H70 Q72 26 60 26 H-22 Q-32 26 -30 12 Z" fill={far ? C.limaEscuro : C.lima} />
    <path d="M22 -10 l14 10 M8 -14 l14 12" stroke={C.coral} strokeWidth={6} strokeLinecap="round" />
  </g>
);

export type PoseLado = { quadril: P; tronco: number; mao: P; tornozelo: P; pe: number; cabeca?: number; cotovelo?: 1 | -1; joelho?: 1 | -1;
  /** lado de longe (L), quando faz algo diferente */ maoL?: P; cotoveloL?: 1 | -1; tornozeloL?: P; joelhoL?: 1 | -1; peL?: number;
  /** gira só a cabeça em relação ao tronco */ pescoco?: number; item?: Item };
export type Item = "garrafa" | "mochila" | "celular";

const Objeto: React.FC<{ tipo: Item; p: P }> = ({ tipo, p }) => (
  <g transform={`translate(${p[0]} ${p[1]})`}>
    {tipo === "garrafa" && <g><rect x={-60} y={-21} width={110} height={42} rx={15} fill="#8FD8FF" stroke="#fff" strokeWidth={5} /><rect x={50} y={-11} width={20} height={22} rx={5} fill={C.coral} /><rect x={-28} y={-21} width={36} height={42} fill="#fff" opacity={0.75} /></g>}
    {tipo === "mochila" && <g><path d="M-22 4 Q-22 -34 0 -34 Q22 -34 22 4" stroke={C.escuro} strokeWidth={10} fill="none" /><rect x={-62} y={0} width={124} height={128} rx={30} fill={C.coral} /><rect x={-42} y={58} width={84} height={52} rx={14} fill={C.coralEscuro} /><path d="M-30 74 H30" stroke={C.lima} strokeWidth={7} strokeLinecap="round" /></g>}
    {tipo === "celular" && <g transform="rotate(-24)"><rect x={-18} y={-50} width={30} height={64} rx={8} fill={C.escuro} /><rect x={-13} y={-43} width={20} height={48} rx={3} fill="#8FD8FF" /></g>}
  </g>
);

/** Vista de lado, olhando para a direita. `tronco` em graus: 90 = em pé, 0 = deitada de bruços */
export const NinaLado: React.FC<{ pose: PoseLado; f: number; humor?: Humor; aceso?: Musculo[]; fala?: number }> = ({ pose, f, humor = "foco", aceso = [], fala }) => {
  const { quadril: q, tronco, mao, tornozelo, pe, cabeca = 0, cotovelo = 1, joelho = -1, pescoco = 0 } = pose;
  const dir: P = [Math.cos(rad(tronco)), -Math.sin(rad(tronco))];
  const frente: P = [-dir[1], dir[0]];
  const omb: P = [q[0] + dir[0] * T, q[1] + dir[1] * T];
  const ombA: P = [omb[0] - dir[0] * 18, omb[1] - dir[1] * 18];
  const aC = rad(tronco + pescoco), dC: P = [Math.cos(aC), -Math.sin(aC)];
  const cab: P = [omb[0] + dC[0] * 98 - dC[1] * 14, omb[1] + dC[1] * 98 + dC[0] * 14];
  const perna = (far: boolean) => {
    const o: P = far ? [16, -7] : [0, 0];
    const h: P = [q[0] + o[0], q[1] + o[1]];
    const { meio, ponta } = dobra(h, far && pose.tornozeloL ? pose.tornozeloL : [tornozelo[0] + o[0], tornozelo[1] + o[1]], COXA, CANELA, far ? pose.joelhoL ?? joelho : joelho);
    const t = far ? "url(#calcaF)" : "url(#calca)";
    return { j: meio, p: ponta, h, el: (
      <g>
        <path d={capsula(meio, ponta, 33, 20)} fill={t} /><path d={capsula(h, meio, 54, 36)} fill={t} />
        <Tenis p={ponta} ang={far ? pose.peL ?? pe : pe} far={far} />
      </g>) };
  };
  const braco = (far: boolean) => {
    const o: P = far ? [20, -8] : [0, 0];
    const s: P = [ombA[0] + o[0], ombA[1] + o[1]];
    const alvo: P = far && pose.maoL ? pose.maoL : [mao[0] + o[0], mao[1] + o[1]];
    const { meio, ponta } = dobra(s, alvo, BRACO, ANTE, far ? pose.cotoveloL ?? cotovelo : cotovelo);
    const t = far ? "url(#peleF)" : "url(#pele)";
    return { c: meio, s, el: (
      <g>
        <path d={capsula(s, meio, 33, 25)} fill={t} /><path d={capsula(meio, ponta, 25, 16)} fill={t} />
        {pose.item && !(far && pose.item !== "garrafa") && <Objeto tipo={pose.item} p={ponta} />}
        <circle cx={ponta[0]} cy={ponta[1]} r={20} fill={t} />
        <path d={capsula(ponta, [ponta[0] + (Math.abs(ponta[1]) < 40 ? 20 : 6), ponta[1] + (Math.abs(ponta[1]) < 40 ? 8 : 12)], 14, 10)} fill={t} />
      </g>) };
  };
  const pF = perna(true), pN = perna(false), bF = braco(true), bN = braco(false);
  const tem = (m: Musculo) => aceso.includes(m);
  const rot = 90 - tronco;
  return (
    <g>
      {bF.el}{pF.el}
      <path d={capsula(omb, [cab[0] - dC[0] * 30, cab[1] - dC[1] * 30], 26, 24)} fill={C.peleSombra} />
      <g transform={`translate(${q[0]} ${q[1]}) rotate(${rot})`}>
        <path d="M-30 -222 C-4 -232 22 -226 34 -210 C62 -196 72 -172 60 -142 C50 -116 42 -96 42 -66 C44 -40 54 -18 52 10 C48 44 4 58 -34 48 C-72 38 -78 2 -62 -28 C-50 -52 -40 -70 -42 -96 C-48 -130 -60 -156 -54 -186 C-50 -206 -42 -216 -30 -222 Z" fill="url(#pele)" />
        <path d="M-30 -222 C-4 -232 22 -226 34 -210 C62 -196 72 -172 60 -142 C56 -130 50 -118 47 -106 C20 -98 -16 -98 -43 -106 C-48 -134 -60 -156 -54 -186 C-50 -206 -42 -216 -30 -222 Z" fill="url(#top)" />
        <path d="M-44 -110 C-16 -101 22 -101 48 -110 L45 -96 C20 -88 -18 -88 -43 -96 Z" fill={C.coralEscuro} />
        <path d="M44 -40 C50 -20 54 -8 52 10 C48 44 4 58 -34 48 C-72 38 -78 2 -62 -28 C-58 -36 -54 -44 -51 -50 C-20 -38 20 -34 44 -40 Z" fill="url(#calca)" />
        {tem("abdomen") && <Aceso a={[26, -98]} b={[30, -36]} larg={17} f={f} />}
        {tem("peito") && <Aceso a={[36, -200]} b={[44, -130]} larg={24} f={f} />}
        {tem("costas") && <Aceso a={[-36, -196]} b={[-26, -90]} larg={22} f={f} />}
      </g>
      {pN.el}
      {tem("quadriceps") && <Aceso a={pN.h} b={pN.j} larg={25} desvio={-16} f={f} />}
      {tem("posterior") && <Aceso a={pN.h} b={pN.j} larg={22} desvio={20} f={f} />}
      {tem("gluteo") && <g transform={`translate(${q[0]} ${q[1]}) rotate(${rot})`}><Aceso a={[-32, -24]} b={[-30, 40]} larg={34} f={f} de={0} ate={1} /></g>}
      {tem("panturrilha") && <Aceso a={pN.j} b={pN.p} larg={18} desvio={10} de={0.05} ate={0.6} f={f} />}
      <g transform={`translate(${cab[0]} ${cab[1]}) rotate(${rot - pescoco + cabeca})`}><CabecaLado humor={humor} f={f} fala={fala} /></g>
      {bN.el}
      {tem("ombro") && <circle cx={bN.s[0]} cy={bN.s[1]} r={34} fill="url(#brasa)" />}
      {tem("triceps") && <Aceso a={bN.s} b={bN.c} larg={19} desvio={9} f={f} />}
      {tem("biceps") && <Aceso a={bN.s} b={bN.c} larg={17} desvio={-9} f={f} />}
    </g>
  );
};

/** Vista de frente: apresentação, comemoração e chamadas */
export type Gesto = "oi" | "forte" | "cintura" | "aponta" | "vibra" | "livre";
export const NinaFrente: React.FC<{ gesto: Gesto; f: number; humor?: Humor; fala?: number; aceso?: Musculo[]; braco?: number; abre?: number; item?: Item }> = ({ gesto, f, humor = "feliz", fala, aceso = [], braco: angB = 0, abre = 0, item }) => {
  const r = Math.sin(f / 11) * 4;
  const yO = -536 + r, yQ = -345 + r * 0.4;
  const eO: P = [-74, yO], dO: P = [74, yO];
  const ac = Math.sin(f / 4) * 22;
  const alvo: Record<Gesto, [P, 1 | -1, P, 1 | -1]> = {
    oi: [[-64, yQ - 26], 1, [168 + ac, yO - 150], 1],
    forte: [[-146, yO - 104], -1, [146, yO - 104], 1],
    cintura: [[-64, yQ - 26], 1, [64, yQ - 26], -1],
    aponta: [[-64, yQ - 26], 1, [226, yO - 96], 1],
    livre: [[-74 - 214 * Math.sin(rad(angB)), yO + 214 * Math.cos(rad(angB))], 1, [74 + 214 * Math.sin(rad(angB)), yO + 214 * Math.cos(rad(angB))], -1],
    vibra: [[-150, yO - 170 + ac], -1, [150, yO - 170 - ac], 1],
  };
  const [me, le, md, ld] = alvo[gesto];
  const braco = (s: P, m: P, l: 1 | -1) => {
    const { meio, ponta } = dobra(s, m, BRACO, ANTE, l);
    return (
      <g>
        <path d={capsula(s, meio, 31, 25)} fill="url(#pele)" /><path d={capsula(meio, ponta, 25, 17)} fill="url(#pele)" />
        {item && <Objeto tipo={item} p={ponta} />}
        <circle cx={ponta[0]} cy={ponta[1]} r={23} fill="url(#pele)" />
        {aceso.includes("ombro") && <circle cx={s[0]} cy={s[1]} r={40} fill="url(#brasa)" />}
        {gesto === "oi" && s[0] > 0 && [-32, -8, 16, 40].map((g) => <path key={g} d={capsula(ponta, [ponta[0] + Math.sin(rad(g)) * 42, ponta[1] - Math.cos(rad(g)) * 42], 9, 8)} fill={C.peleLuz} />)}
        {gesto === "aponta" && s[0] > 0 && <path d={capsula(ponta, [ponta[0] + 34, ponta[1] - 34], 10, 8)} fill={C.peleLuz} />}
        {gesto === "forte" && <path d={`M${(s[0] + meio[0]) / 2 - 22} ${(s[1] + meio[1]) / 2 - 20} q22 -24 44 0`} stroke={C.peleSombra} strokeWidth={6} fill="none" strokeLinecap="round" />}
        {aceso.includes("biceps") && <Aceso a={s} b={meio} larg={20} f={f} />}
      </g>
    );
  };
  return (
    <g>
      {[-1, 1].map((l) => (
        <g key={l}>
          <path d={capsula([l * (46 + abre * 0.52), -190], [l * (50 + abre), -38], 33, 21)} fill="url(#calca)" /><path d={capsula([l * 38, yQ + 10], [l * (46 + abre * 0.52), -190], 52, 35)} fill="url(#calca)" />
          <g transform={`translate(${l * (54 + abre)} -26)`}><path d="M-28 -14 C-28 -30 28 -30 28 -14 C36 -2 38 8 36 14 H-36 C-38 8 -36 -2 -28 -14 Z" fill="#fff" /><path d="M-38 12 H38 Q40 26 28 26 H-28 Q-40 26 -38 12 Z" fill={C.lima} /><path d="M-12 -14 H12 M-14 -3 H14" stroke={C.coral} strokeWidth={6} strokeLinecap="round" /></g>
        </g>
      ))}
      <Cachos x={0} y={yO - 190} r={60} />
      <path d={capsula([0, yO + 4], [0, yO - 50], 28, 26)} fill={C.peleSombra} />
      <g transform={`translate(0 ${yQ})`}>
        <path d="M-84 -206 C-60 -226 60 -226 84 -206 C88 -160 74 -120 60 -86 C60 -50 80 -24 88 8 C60 40 -60 40 -88 8 C-80 -24 -60 -50 -60 -86 C-74 -120 -88 -160 -84 -206 Z" fill="url(#pele)" />
        <path d="M-84 -206 C-70 -216 -52 -219 -40 -220 C-36 -186 36 -186 40 -220 C52 -219 70 -216 84 -206 C88 -168 78 -134 66 -104 C30 -94 -30 -94 -66 -104 C-78 -134 -88 -168 -84 -206 Z" fill="url(#top)" />
        <path d="M-67 -108 C-30 -97 30 -97 67 -108 L62 -93 C30 -83 -30 -83 -62 -93 Z" fill={C.coralEscuro} />
        <path d="M0 -84 V-44 M-20 -76 Q-26 -60 -22 -46 M20 -76 Q26 -60 22 -46" stroke={C.peleSombra} strokeWidth={5} fill="none" strokeLinecap="round" opacity={0.7} />
        <path d="M-71 -38 C-40 -24 40 -24 71 -38 C80 -20 86 -8 90 10 C84 48 20 50 0 34 C-20 50 -84 48 -90 10 C-86 -8 -80 -20 -71 -38 Z" fill="url(#calca)" />
        {aceso.includes("abdomen") && <Aceso a={[0, -90]} b={[0, -30]} larg={34} f={f} de={0} ate={1} />}
      </g>
      {braco(eO, me, le)}{braco(dO, md, ld)}
      <g transform={`translate(0 ${yO - 108}) rotate(${Math.sin(f / 17) * 3})`}>
        <path d="M-74 -8 C-78 -70 -40 -92 0 -92 C40 -92 78 -70 74 -8 C72 46 40 78 0 78 C-40 78 -72 46 -74 -8 Z" fill="url(#pele)" />
        {[-1, 1].map((l) => <g key={l}><circle cx={l * 74} cy={8} r={15} fill={C.pele} /><circle cx={l * 76} cy={30} r={7} fill={C.lima} /></g>)}
        <path d="M-80 0 C-92 -70 -46 -102 0 -102 C46 -102 92 -70 80 0 C72 -18 66 -34 58 -46 C20 -58 -20 -58 -58 -46 C-66 -34 -72 -18 -80 0 Z" fill="url(#cabelo)" />
        <path d="M-82 -30 C-50 -72 50 -72 82 -30 L76 -8 C46 -46 -46 -46 -76 -8 Z" fill={C.lima} stroke={C.limaEscuro} strokeWidth={3} />
        <Olho x={-30} y={4} w={14} humor={humor} f={f} olhar={1} /><Olho x={30} y={4} w={14} humor={humor === "pisca" ? "pisca" : humor} f={f} olhar={humor === "forca" ? -1 : 1} />
        <path d="M-46 -24 Q-30 -34 -16 -25 M16 -25 Q30 -34 46 -24" stroke={C.cabelo} strokeWidth={8} fill="none" strokeLinecap="round" />
        <path d="M-5 22 Q0 28 6 22" stroke={C.peleSombra} strokeWidth={6} fill="none" strokeLinecap="round" />
        <ellipse cx={-46} cy={30} rx={13} ry={8} fill={C.coral} opacity={0.35} /><ellipse cx={46} cy={30} rx={13} ry={8} fill={C.coral} opacity={0.35} />
        <Boca x={0} y={44} w={22} humor={humor} fala={fala} />
      </g>
    </g>
  );
};
