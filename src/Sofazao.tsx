import React from "react";
import { C } from "./tema";

/** Sofazão, o sofá folgado que tenta fazer todo mundo desistir. Origem = chão, no meio. Largura ≈ 640. */
export const Sofazao: React.FC<{ f: number; humor?: "folgado" | "bravo" | "derrotado" | "susto"; fala?: number }> = ({ f, humor = "folgado", fala = 0 }) => {
  const r = Math.sin(f / 16) * 5;
  const E = C.escuro;
  const tampa = humor === "folgado" ? 0.5 : humor === "bravo" ? 0.3 : 0;
  return (
    <g>
      {[-230, 230].map((x) => <rect key={x} x={x - 16} y={-40} width={32} height={40} rx={8} fill={C.pisoEscuro} />)}
      <path d={`M-250 -60 V${-290 - r} Q-250 ${-350 - r} -190 ${-350 - r} H190 Q250 ${-350 - r} 250 ${-290 - r} V-60 Z`} fill="url(#sofa)" />
      <path d={`M0 ${-346 - r} V-190`} stroke={C.petroleoEscuro} strokeWidth={5} opacity={0.5} />
      <path d="M-240 -150 Q-240 -186 -204 -186 H-4 V-60 H-240 Z M240 -150 Q240 -186 204 -186 H4 V-60 H240 Z" fill={C.petroleo} stroke={C.petroleoEscuro} strokeWidth={5} />
      {[-1, 1].map((l) => <path key={l} transform={`scale(${l} 1)`} d="M228 -34 V-190 Q228 -236 274 -236 Q322 -236 322 -190 V-52 Q322 -34 304 -34 Z" fill="url(#sofaE)" />)}
      <rect x={-236} y={-86} width={472} height={52} rx={14} fill={C.petroleoEscuro} />
      <g transform={`translate(0 ${-268 - r})`}>
        {[-66, 66].map((x) => (
          <g key={x}>
            <clipPath id={`sf${x}`}><ellipse cx={x} cy={0} rx={34} ry={38} /></clipPath>
            <ellipse cx={x} cy={0} rx={34} ry={38} fill="#fff" />
            <circle cx={x + Math.sin(f / 23) * 8} cy={humor === "derrotado" ? 14 : 8} r={humor === "susto" ? 10 : 17} fill={E} />
            <rect clipPath={`url(#sf${x})`} x={x - 40} y={-42} width={80} height={80 * tampa} fill={C.petroleoEscuro} />
          </g>
        ))}
        {humor === "bravo" && <path d="M-104 -56 L-36 -34 M104 -56 L36 -34" stroke={E} strokeWidth={13} strokeLinecap="round" />}
        {humor === "derrotado" && <path d="M-100 -38 L-40 -58 M100 -38 L40 -58" stroke={E} strokeWidth={12} strokeLinecap="round" />}
        {fala > 0.12 || humor === "susto" ? <ellipse cx={0} cy={62} rx={30} ry={humor === "susto" ? 22 : 24 * fala} fill="#0B3F3C" />
          : <path d={humor === "folgado" ? "M-38 56 Q10 78 44 46" : humor === "bravo" ? "M-36 68 Q0 44 36 68" : "M-34 70 Q0 48 34 70"} stroke={E} strokeWidth={10} fill="none" strokeLinecap="round" />}
      </g>
    </g>
  );
};

/** Sofazão de lado (vira apoio para as mãos). Origem = chão, na frente do assento; assento a 165 de altura. */
export const SofazaoLado: React.FC<{ f: number; peso?: number }> = ({ f, peso = 0 }) => {
  const a = peso * 8;
  return (
    <g>
      <rect x={20} y={-34} width={26} height={34} rx={7} fill={C.pisoEscuro} /><rect x={352} y={-34} width={26} height={34} rx={7} fill={C.pisoEscuro} />
      <path d="M290 -30 V-330 Q294 -392 352 -392 Q402 -392 402 -330 V-30 Z" fill="url(#sofaE)" />
      <rect x={0} y={-100} width={384} height={72} rx={20} fill={C.petroleoEscuro} />
      <path d={`M-6 ${-140 + a} Q-6 ${-165 + a} 22 ${-165 + a} H304 V-92 H22 Q-6 -92 -6 -112 Z`} fill="url(#sofa)" />
      <g transform="translate(348 -318)">
        {[-20, 24].map((x) => <g key={x}><ellipse cx={x} cy={0} rx={17} ry={22} fill="#fff" /><circle cx={x - 6} cy={4} r={8} fill={C.escuro} /></g>)}
        <path d={`M-42 -${32 + a} L-12 -28 M46 -${32 + a} L18 -28`} stroke={C.escuro} strokeWidth={8} strokeLinecap="round" />
        <path d={`M-22 46 q8 ${-10 + Math.sin(f / 3) * 4} 16 0 t16 0 t16 0`} stroke={C.escuro} strokeWidth={7} fill="none" strokeLinecap="round" />
      </g>
    </g>
  );
};
