import React from "react";
import { capsula, P } from "./corpo";
import { C } from "./tema";

/** Partes do corpo que falam. Origem = chão, centro. Altura ≈ 620. */
export type Parte = "joelho" | "coracao" | "musculo" | "gluteo" | "coluna" | "cerebro" | "barriga" | "panturrilha" | "osso" | "ombro" | "pulmao";
export type HumorParte = "feliz" | "triste" | "bravo" | "dor" | "sono";
const E = C.escuro;

const CORPO: Record<Parte, { cor: string; esc: string; luz: string; face: P; mao: P; el: (f: number) => React.ReactNode }> = {
  coracao: { cor: "#F2405A", esc: "#B81F3C", luz: "#FF7C8C", face: [0, -330], mao: [196, -330], el: (f) => { const k = 1 + Math.max(0, Math.sin(f / 5)) * 0.05; return <g transform={`translate(0 -310) scale(${k}) translate(0 310)`}>
    <path d="M-40 -500 Q-50 -590 -120 -600 M20 -500 Q30 -600 100 -610" stroke="#5B7BFF" strokeWidth={40} fill="none" strokeLinecap="round" /><path d="M0 -120 C-250 -250 -240 -520 -90 -520 C-40 -520 -10 -490 0 -460 C10 -490 40 -520 90 -520 C240 -520 250 -250 0 -120 Z" fill="#F2405A" stroke="#B81F3C" strokeWidth={8} /><path d="M-150 -420 Q-140 -480 -90 -488" stroke="#FF9AA8" strokeWidth={22} fill="none" strokeLinecap="round" /></g>; } },
  musculo: { cor: "#E8523F", esc: "#A92F24", luz: "#FF8C73", face: [0, -320], mao: [180, -330], el: () => <g>
    <path d="M-30 -560 L-20 -500 H20 L30 -560 Z M-30 -90 L-20 -150 H20 L30 -90 Z" fill="#FFF3E0" stroke="#D9C4A5" strokeWidth={6} /><path d="M0 -520 C150 -500 200 -400 196 -320 C192 -220 120 -140 0 -128 C-120 -140 -192 -220 -196 -320 C-200 -400 -150 -500 0 -520 Z" fill="#E8523F" stroke="#A92F24" strokeWidth={8} />
    {[-120, -62, 62, 120].map((x) => <path key={x} d={`M${x * 0.5} -490 Q${x * 1.35} -320 ${x * 0.5} -160`} stroke="#FF9A82" strokeWidth={9} fill="none" strokeLinecap="round" opacity={0.6} />)}</g> },
  gluteo: { cor: "#F08A4B", esc: "#B95A24", luz: "#FFB184", face: [0, -330], mao: [216, -320], el: () => <g><path d="M0 -480 C40 -540 220 -520 226 -330 C230 -170 120 -110 0 -150 C-120 -110 -230 -170 -226 -330 C-220 -520 -40 -540 0 -480 Z" fill="#F08A4B" stroke="#B95A24" strokeWidth={8} /><path d="M0 -480 V-420 M0 -230 V-150" stroke="#B95A24" strokeWidth={9} strokeLinecap="round" /><path d="M-190 -380 Q-180 -450 -120 -470" stroke="#FFC9A6" strokeWidth={22} fill="none" strokeLinecap="round" /></g> },
  joelho: { cor: "#FFE9CF", esc: "#C9A679", luz: "#fff", face: [0, -330], mao: [176, -320], el: () => <g>
    <path d="M-74 -600 H74 L92 -470 H-92 Z M-70 -90 H70 L88 -200 H-88 Z" fill="#FFE9CF" stroke="#C9A679" strokeWidth={8} /><path d="M-118 -480 Q-60 -530 0 -490 Q60 -530 118 -480 Q130 -440 100 -430 H-100 Q-130 -440 -118 -480 Z" fill="#FFF6E8" stroke="#C9A679" strokeWidth={8} /><path d="M-110 -190 Q0 -150 110 -190 V-230 H-110 Z" fill="#8FD8FF" /><ellipse cx={0} cy={-330} rx={168} ry={142} fill="#FFF6E8" stroke="#C9A679" strokeWidth={8} /><path d="M-118 -390 Q-100 -436 -54 -446" stroke="#fff" strokeWidth={20} strokeLinecap="round" fill="none" /></g> },
  osso: { cor: "#FFF6E8", esc: "#C9A679", luz: "#fff", face: [0, -330], mao: [110, -330], el: () => <g><path d="M-84 -470 C-190 -470 -190 -610 -80 -600 C-50 -650 50 -650 80 -600 C190 -610 190 -470 84 -470 L90 -220 C190 -220 190 -90 80 -100 C50 -50 -50 -50 -80 -100 C-190 -90 -190 -220 -90 -220 Z" fill="#FFF6E8" stroke="#C9A679" strokeWidth={8} /></g> },
  coluna: { cor: "#FFE9CF", esc: "#C9A679", luz: "#fff", face: [0, -360], mao: [150, -330], el: (f) => <g>{[0, 1, 2, 3, 4].map((i) => { const x = Math.sin(i * 0.9 + f / 20) * 14, y = -560 + i * 104, g = i === 2 || i === 1; return <g key={i}><ellipse cx={x} cy={y + 52} rx={84} ry={20} fill="#8FD8FF" /><path d={`M${x - 160} ${y - 4} Q${x - 110} ${y - 26} ${x - 96} ${y - 38} H${x + 96} Q${x + 110} ${y - 26} ${x + 160} ${y - 4} Q${x + 120} ${y + 18} ${x + 96} ${y + 36} H${x - 96} Q${x - 120} ${y + 18} ${x - 160} ${y - 4} Z`} fill={g ? "#FFF6E8" : "#FFE9CF"} stroke="#C9A679" strokeWidth={7} /></g>; })}<ellipse cx={0} cy={-352} rx={140} ry={108} fill="#FFF6E8" stroke="#C9A679" strokeWidth={7} /></g> },
  cerebro: { cor: "#FF9EC0", esc: "#CC5B86", luz: "#FFC9DC", face: [0, -290], mao: [214, -310], el: () => <g><path d="M-40 -130 Q-30 -90 20 -90 Q50 -110 40 -160 Z" fill="#CC5B86" /><path d="M-190 -220 C-260 -290 -240 -380 -190 -400 C-190 -490 -90 -540 -40 -510 C10 -560 120 -540 140 -480 C220 -480 250 -390 220 -340 C250 -270 210 -190 140 -190 C90 -140 -10 -150 -40 -170 C-100 -140 -180 -160 -190 -220 Z" fill="#FF9EC0" stroke="#CC5B86" strokeWidth={8} /><path d="M-40 -508 Q-20 -450 -70 -420 M140 -478 Q100 -460 110 -420 M-188 -398 Q-140 -410 -130 -370 M218 -342 Q180 -360 160 -330 M20 -440 q30 -30 60 0 M-186 -224 q30 -30 60 -4" stroke="#CC5B86" strokeWidth={9} fill="none" strokeLinecap="round" /></g> },
  barriga: { cor: "#E09A66", esc: "#96552D", luz: "#F3BE93", face: [0, -420], mao: [196, -340], el: () => <g><path d="M-170 -560 Q0 -600 170 -560 Q196 -340 160 -120 Q0 -80 -160 -120 Q-196 -340 -170 -560 Z" fill="#E09A66" stroke="#96552D" strokeWidth={8} />{[0, 1].map((l) => [-1, 1].map((s) => <rect key={`${l}${s}`} x={s > 0 ? 10 : -118} y={-300 + l * 86} width={108} height={74} rx={28} fill="#F3BE93" stroke="#96552D" strokeWidth={6} />))}</g> },
  panturrilha: { cor: "#E09A66", esc: "#96552D", luz: "#F3BE93", face: [0, -380], mao: [150, -360], el: () => <g><path d="M-96 -600 H96 C190 -480 190 -340 120 -230 C100 -190 96 -150 96 -96 H-70 C-70 -150 -80 -190 -104 -230 C-170 -340 -180 -480 -96 -600 Z" fill="#E09A66" stroke="#96552D" strokeWidth={8} /><path d="M0 -250 V-150" stroke="#96552D" strokeWidth={10} strokeLinecap="round" opacity={0.6} /></g> },
  ombro: { cor: "#FF7A5A", esc: "#B8402A", luz: "#FFB49E", face: [0, -330], mao: [190, -320], el: () => <g><path d="M-190 -250 C-200 -450 -110 -560 0 -560 C110 -560 200 -450 190 -250 C150 -170 60 -150 0 -96 C-60 -150 -150 -170 -190 -250 Z" fill="#FF7A5A" stroke="#B8402A" strokeWidth={8} /><path d="M-70 -530 Q-120 -400 -66 -190 M70 -530 Q120 -400 66 -190" stroke="#FFB49E" strokeWidth={9} fill="none" opacity={0.7} /></g> },
  pulmao: { cor: "#FF9EA8", esc: "#C95766", luz: "#FFC9CF", face: [0, -300], mao: [226, -290], el: (f) => { const k = 1 + Math.sin(f / 14) * 0.035; return <g transform={`translate(0 -300) scale(${k}) translate(0 300)`}><path d="M0 -600 V-480 M0 -480 L-60 -430 M0 -480 L60 -430" stroke="#8FD8FF" strokeWidth={42} strokeLinecap="round" fill="none" /><path d="M-30 -460 C-110 -540 -240 -380 -232 -200 C-228 -110 -90 -120 0 -170 C90 -120 228 -110 232 -200 C240 -380 110 -540 30 -460 Q0 -430 -30 -460 Z" fill="#FF9EA8" stroke="#C95766" strokeWidth={8} /></g>; } },
};

const Rosto: React.FC<{ h: HumorParte; f: number; fala: number }> = ({ h, f, fala }) => {
  const pisca = h === "sono" || f % 88 > 84;
  return (
    <g>
      {[-56, 56].map((x) => pisca ? <path key={x} d={`M${x - 28} 0 Q${x} ${h === "sono" ? 20 : -18} ${x + 28} 0`} stroke={E} strokeWidth={10} fill="none" strokeLinecap="round" />
        : h === "dor" ? <path key={x} transform={`translate(${x} 0) scale(${x < 0 ? 1 : -1} 1)`} d="M-24 -20 L20 0 L-24 20" stroke={E} strokeWidth={12} fill="none" strokeLinecap="round" strokeLinejoin="round" />
        : <g key={x}><ellipse cx={x} cy={0} rx={33} ry={40} fill="#fff" stroke={E} strokeWidth={5} /><circle cx={x + Math.sin(f / 27) * 7} cy={h === "triste" ? 12 : 5} r={18} fill={E} /><circle cx={x + 8 + Math.sin(f / 27) * 7} cy={-4} r={6} fill="#fff" /></g>)}
      {h === "bravo" && <path d="M-98 -62 L-28 -40 M98 -62 L28 -40" stroke={E} strokeWidth={14} strokeLinecap="round" />}
      {(h === "triste" || h === "dor") && <path d="M-96 -46 L-30 -64 M96 -46 L30 -64" stroke={E} strokeWidth={12} strokeLinecap="round" />}
      {h === "feliz" && <path d="M-88 -56 Q-56 -74 -28 -58 M88 -56 Q56 -74 28 -58" stroke={E} strokeWidth={10} strokeLinecap="round" fill="none" />}
      {h === "triste" && <path d={`M-88 ${34 + (f % 40)} q-12 18 0 26 q12 -8 0 -26`} fill="#5CC3FF" />}
      <ellipse cx={-92} cy={44} rx={18} ry={11} fill={C.coral} opacity={0.4} /><ellipse cx={92} cy={44} rx={18} ry={11} fill={C.coral} opacity={0.4} />
      {fala > 0.12 ? <ellipse cx={0} cy={62} rx={27} ry={8 + 22 * fala} fill="#7A1230" /> : h === "feliz" ? <path d="M-32 52 Q0 96 32 52 Z" fill="#fff" stroke="#7A1230" strokeWidth={7} strokeLinejoin="round" /> : h === "sono" ? <ellipse cx={0} cy={60} rx={14} ry={10 + Math.sin(f / 14) * 5} fill="#7A1230" /> : <path d="M-28 70 Q0 48 28 70" stroke="#7A1230" strokeWidth={10} fill="none" strokeLinecap="round" />}
    </g>
  );
};

export const Corpinho: React.FC<{ parte: Parte; f: number; humor?: HumorParte; fala?: number }> = ({ parte, f, humor = "feliz", fala = 0 }) => {
  const d = CORPO[parte], [mx, my] = d.mao, bal = Math.sin(f / 9) * 5, ac = Math.sin(f / 5);
  const cima = humor === "feliz", treme = humor === "dor" ? Math.sin(f * 1.8) * 5 : 0;
  return (
    <g transform={`translate(${treme} 0)`}>
      {[-1, 1].map((l) => <g key={l}><path d={capsula([l * 50, -150], [l * 58, -30], 17, 15)} fill={d.esc} /><path d={`M${l * 58 - 36} 0 Q${l * 58 - 36} -38 ${l * 58} -38 Q${l * 58 + 36} -38 ${l * 58 + 36} 0 Z`} fill="#fff" stroke={C.limaEscuro} strokeWidth={6} /></g>)}
      <g transform={`translate(0 ${bal}) rotate(${Math.sin(f / 18) * 2})`}>
        {[-1, 1].map((l) => { const sobe = cima && l > 0; const c: P = [l * (mx + 46), my + (sobe ? -20 : 54)], m: P = [l * (mx + (sobe ? 74 + ac * 14 : humor === "bravo" ? -6 : 34)), my + (sobe ? -120 : humor === "bravo" ? 74 : 128)]; return <g key={l}><path d={capsula([l * (mx - 24), my], c, 17, 15)} fill={d.esc} /><path d={capsula(c, m, 15, 14)} fill={d.esc} /><circle cx={m[0]} cy={m[1]} r={27} fill="#fff" stroke={E} strokeWidth={5} /></g>; })}
        {d.el(f)}
        <g transform={`translate(${d.face[0]} ${d.face[1]})`}><Rosto h={humor} f={f} fala={fala} /></g>
      </g>
      {humor === "sono" && [0, 1, 2].map((i) => { const k = ((f + i * 22) % 66) / 66; return <text key={i} x={150 + k * 80} y={-500 - k * 150} fontSize={50 + k * 30} fontWeight={900} fill={C.violeta} opacity={1 - k}>z</text>; })}
      {humor === "dor" && [0, 1, 2].map((i) => <path key={i} transform={`rotate(${-40 + i * 40} 0 -330)`} d="M0 -650 l-14 34 h24 l-14 34" stroke="#FFC400" strokeWidth={12} fill="none" strokeLinejoin="round" strokeLinecap="round" opacity={0.6 + 0.4 * Math.sin(f / 3 + i)} />)}
    </g>
  );
};

export const FolhaPartes: React.FC = () => (
  <svg width={2400} height={1500} viewBox="0 0 2400 1500" style={{ background: C.creme }}>
    {(Object.keys(CORPO) as Parte[]).map((p, i) => <g key={p} transform={`translate(${270 + (i % 6) * 390} ${730 + Math.floor(i / 6) * 720}) scale(0.95)`}><Corpinho parte={p} f={20 + i * 7} humor={(["feliz", "triste", "bravo", "dor", "sono"] as const)[i % 5]} fala={i % 4 === 3 ? 0.7 : 0} /><text x={-60} y={40} fontSize={34}>{p}</text></g>)}
  </svg>
);
