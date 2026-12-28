import React from "react";
import { EX } from "./biblioteca";
import { C } from "./tema";
import { Humor, Musculo, NinaFrente, NinaLado } from "./Nina";
import { SofazaoLado } from "./Sofazao";

const suave = (t: number) => t * t * (3 - 2 * t);
const rep = (k: number) => k < 0.45 ? suave(k / 0.45) : k < 0.55 ? 1 : k < 0.92 ? 1 - suave((k - 0.55) / 0.37) : 0;

/** Exercício da biblioteca animado, com apoio (sofá/parede). Origem do grupo = chão. */
export const Palco: React.FC<{ ex: string; f: number; t?: number; ciclo?: number; aceso?: Musculo[]; humor?: Humor; fala?: number }> = ({ ex, f, t, ciclo, aceso, humor, fala }) => {
  const x = EX[ex];
  if (!x) throw new Error("exercício desconhecido: " + ex);
  const c = ciclo ?? x.ciclo ?? 58, k = t ?? (x.parado ? 1 : rep((f % c) / c)), l = Math.floor(f / c) % 2;
  const h = humor ?? x.humor ?? (k > 0.5 && !x.parado ? "forca" : "foco");
  const ac = aceso ?? x.ac;
  if (x.frente) {
    const p = x.frente(k);
    return <g transform={`translate(0 ${-(p.pulo ?? 0)})`}><NinaFrente gesto="livre" braco={p.braco} abre={p.abre} item={p.item} f={f} humor={humor ?? "feliz"} aceso={ac} fala={fala} /></g>;
  }
  const treme = x.parado && h === "forca" ? Math.sin(f * 1.7) * 1.6 : 0;
  return (
    <g>
      {x.parede !== undefined && <g><path d={x.parede > 0 ? `M${x.parede} 0 V-1800 h1200 V0 Z` : `M${x.parede} 0 V-1800 h-1200 V0 Z`} fill={C.paredeEscura} /><path d={`M${x.parede} 0 V-1800`} stroke="#fff" strokeWidth={10} opacity={0.8} /></g>}
      {x.sofa === "frente" && <g transform="translate(400 0)"><SofazaoLado f={f} peso={k} /></g>}
      {x.sofa === "tras" && <g transform={`translate(${ex === "tricepsSofa" ? -34 : -104} 0) scale(-1 1)`}><SofazaoLado f={f} peso={k} /></g>}
      <g transform={`translate(0 ${treme})`}><NinaLado pose={x.pose!(k, l)} f={f} aceso={ac} humor={h} fala={fala} /></g>
    </g>
  );
};

/** Folha de conferência com todos os exercícios no início e no fim do movimento */
export const FolhaEx: React.FC<{ so?: string[] }> = ({ so }) => {
  const nomes = so ?? Object.keys(EX), W = 400, H = 400, col = 10;
  return (
    <svg width={4000} height={so ? 1200 : 4000} viewBox={so ? "0 0 4000 1200" : "0 0 4000 4000"} style={{ background: C.creme }}>
      <DegradesLocal />
      {nomes.map((n, i) => [0, 1].map((t) => {
        const j = i * 2 + t, cx = (j % col) * W, cy = Math.floor(j / col) * H, x = EX[n];
        return <svg key={n + t} x={cx} y={cy} width={W - 4} height={H - 4} viewBox="0 560 1080 960"><rect y={560} width={1080} height={960} fill={t ? "#FFE3D0" : "#FFF"} /><rect y={1348} width={1080} height={200} fill={C.piso} /><g transform={`translate(${x.x} 1348) scale(${x.e})`}><Palco ex={n} f={3 + t * 0} t={t} /></g><text x={20} y={1480} fontSize={70} fontWeight={900}>{n}</text></svg>;
      }))}
    </svg>
  );
};
import { Degrades as DegradesLocal } from "./corpo";
