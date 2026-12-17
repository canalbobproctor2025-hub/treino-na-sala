import React from "react";
import { C } from "./tema";

/** Cenário da sala, 1080x1920. `chao` = altura da linha do chão */
export const CHAO = 1330;
export const Sala: React.FC<{ noite?: boolean; tapete?: boolean; moveis?: boolean; cores?: [string, string, string]; festa?: boolean }> = ({ noite, tapete = true, moveis = true, cores = [C.creme, C.parede, "#B79BFF"], festa }) => (
  <g>
    <defs>
      <linearGradient id="par" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={noite ? "#4B3A86" : cores[0]} /><stop offset="1" stopColor={noite ? "#2F2260" : cores[1]} /></linearGradient>
      <linearGradient id="pis" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#DDA37A" /><stop offset="1" stopColor={C.piso} /></linearGradient>
    </defs>
    <rect width={1080} height={CHAO - 90} fill="url(#par)" />
    {moveis && <g opacity={0.9}>
      <g transform="translate(70 470)"><rect width={250} height={320} rx={18} fill="#fff" /><rect x={16} y={16} width={218} height={288} rx={8} fill={noite ? "#1B1446" : "#BFE9FF"} />
        {noite ? <circle cx={170} cy={76} r={30} fill="#FFF3B8" /> : <><circle cx={176} cy={76} r={34} fill="#FFE27A" /><path d="M16 304 V236 Q70 196 126 232 T234 214 V304 Z" fill="#9BD77E" /></>}
        <path d="M125 16 V304 M16 160 H234" stroke="#fff" strokeWidth={12} /></g>
      <g transform="translate(800 520)"><rect width={190} height={150} rx={12} fill="#fff" /><rect x={14} y={14} width={162} height={122} rx={6} fill={C.violeta} /><path d="M40 96 H150 M52 76 V116 M138 76 V116" stroke={C.lima} strokeWidth={12} strokeLinecap="round" /></g>
      <g transform={`translate(960 ${CHAO - 78})`}><path d="M0 -70 C-70 -150 -80 -230 -50 -260 C-20 -220 0 -150 0 -70 C0 -170 10 -260 46 -300 C70 -240 50 -140 0 -70 C30 -140 70 -180 110 -190 C110 -130 60 -80 0 -70" fill="#3DA968" /><path d="M-52 -84 H52 L38 0 H-38 Z" fill={C.coral} /></g>
    </g>}
    {festa && <g><path d="M-10 30 Q135 130 270 40 T540 40 T810 40 T1090 30" stroke="#2C8F57" strokeWidth={12} fill="none" />{Array.from({ length: 13 }, (_, i) => <circle key={i} cx={42 + i * 83} cy={66 + Math.sin(i * 1.5) * 28} r={14} fill={["#FFE14A", C.coral, C.violeta, C.lima][i % 4]} />)}</g>}
    <rect y={CHAO - 90} width={1080} height={1920 - CHAO + 90} fill="url(#pis)" />
    <rect y={CHAO - 100} width={1080} height={18} fill="#fff" opacity={0.85} />
    {[0, 1, 2, 3, 4].map((i) => <path key={i} d={`M0 ${CHAO - 20 + i * i * 22 + i * 60} H1080`} stroke={C.pisoEscuro} strokeWidth={3} opacity={0.35} />)}
    {tapete && <><ellipse cx={540} cy={CHAO + 34} rx={560} ry={82} fill={C.violetaEscuro} opacity={0.25} /><ellipse cx={540} cy={CHAO + 22} rx={550} ry={78} fill={cores[2]} /><ellipse cx={540} cy={CHAO + 22} rx={500} ry={62} fill="none" stroke="#fff" strokeWidth={8} strokeDasharray="26 20" opacity={0.8} /></>}
  </g>
);
