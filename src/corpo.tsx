import React from "react";
import { C } from "./tema";

export type P = [number, number];
export const rad = (g: number) => (g * Math.PI) / 180;
export const mix = (a: number, b: number, t: number) => a + (b - a) * t;
export const mixP = (a: P, b: P, t: number): P => [mix(a[0], b[0], t), mix(a[1], b[1], t)];

/** Membro arredondado que afina de r1 para r2 */
export const capsula = (a: P, b: P, r1: number, r2: number) => {
  const d = Math.max(0.01, Math.hypot(b[0] - a[0], b[1] - a[1]));
  const ang = Math.atan2(b[1] - a[1], b[0] - a[0]);
  const fi = Math.acos(Math.max(-1, Math.min(1, (r1 - r2) / d)));
  const p = (c: P, r: number, t: number) => `${(c[0] + r * Math.cos(t)).toFixed(2)} ${(c[1] + r * Math.sin(t)).toFixed(2)}`;
  const g = fi > Math.PI / 2 ? 1 : 0;
  return `M${p(a, r1, ang + fi)} L${p(b, r2, ang + fi)} A${r2} ${r2} 0 ${g} 0 ${p(b, r2, ang - fi)} L${p(a, r1, ang - fi)} A${r1} ${r1} 0 ${1 - g} 0 ${p(a, r1, ang + fi)} Z`;
};

/** Articulação do meio (cotovelo/joelho). lado: +1 ou -1 escolhe para onde dobra */
export const dobra = (a: P, b: P, l1: number, l2: number, lado: 1 | -1): { meio: P; ponta: P } => {
  const dx = b[0] - a[0], dy = b[1] - a[1];
  const d = Math.min(l1 + l2 - 0.5, Math.max(Math.abs(l1 - l2) + 0.5, Math.hypot(dx, dy)));
  const dir = Math.atan2(dy, dx);
  const A = Math.acos((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d));
  return {
    meio: [a[0] + l1 * Math.cos(dir + lado * A), a[1] + l1 * Math.sin(dir + lado * A)],
    ponta: [a[0] + d * Math.cos(dir), a[1] + d * Math.sin(dir)],
  };
};

export const Degrades: React.FC = () => (
  <defs>
    {([["pele", C.peleLuz, C.pele], ["peleF", C.pele, C.peleSombra], ["calca", "#7847F0", C.violeta], ["calcaF", C.violeta, C.violetaEscuro],
      ["top", "#FF7F73", C.coral], ["cabelo", C.cabeloLuz, C.cabelo], ["sofa", "#35C4B7", C.petroleo], ["sofaE", C.petroleo, C.petroleoEscuro]] as const).map(([id, a, b]) => (
      <linearGradient key={id} id={id} x1="0" y1="0" x2="0.35" y2="1"><stop offset="0" stopColor={a} /><stop offset="1" stopColor={b} /></linearGradient>
    ))}
    <radialGradient id="brasa"><stop offset="0" stopColor="#FFE14A" /><stop offset="0.55" stopColor={C.brasa} /><stop offset="1" stopColor={C.errado} stopOpacity="0" /></radialGradient>
  </defs>
);

/** Músculo aceso ao longo de um segmento */
export const Aceso: React.FC<{ a: P; b: P; larg: number; desvio?: number; f: number; de?: number; ate?: number }> = ({ a, b, larg, desvio = 0, f, de = 0.1, ate = 0.9 }) => {
  const ang = Math.atan2(b[1] - a[1], b[0] - a[0]);
  const L = Math.hypot(b[0] - a[0], b[1] - a[1]);
  const m = (de + ate) / 2;
  const x = mix(a[0], b[0], m) - Math.sin(ang) * desvio, y = mix(a[1], b[1], m) + Math.cos(ang) * desvio;
  const s = 1 + Math.sin(f / 4) * 0.07;
  const c = (L * (ate - de)) / 2;
  return (
    <g transform={`translate(${x} ${y}) rotate(${(ang * 180) / Math.PI}) scale(${s})`}>
      <ellipse rx={c * 1.35} ry={larg * 1.5} fill="url(#brasa)" opacity={0.75} />
      <ellipse rx={c} ry={larg * 0.72} fill={C.brasa} />
      {[-0.36, 0, 0.36].map((k) => (
        <path key={k} d={`M${-c * 0.75} ${k * larg * 0.5} Q0 ${k * larg * 1.3} ${c * 0.75} ${k * larg * 0.5}`} stroke="#FFE08A" strokeWidth={5} fill="none" strokeLinecap="round" />
      ))}
    </g>
  );
};
