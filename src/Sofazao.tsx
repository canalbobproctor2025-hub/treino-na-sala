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
