import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame } from "remotion";
import { Degrades } from "./corpo";
import { agachamento, flexao, repeticao } from "./exercicios";
import { Gesto, Humor, Musculo, NinaFrente, NinaLado } from "./Nina";
import { CHAO, Sala } from "./Sala";
import { Sofazao } from "./Sofazao";
import { ARROBA, C, fonteTexto, fonteTitulo } from "./tema";

const Tela: React.FC<{ w?: number; h?: number; children: React.ReactNode }> = ({ w = 1080, h = 1920, children }) => (
  <svg width={w} height={h} viewBox={`0 0 ${w} ${h}`} style={{ position: "absolute", inset: 0 }}><Degrades />{children}</svg>
);
export const Etiqueta: React.FC<{ cor: string; texto?: string; tam?: number; children: React.ReactNode }> = ({ cor, texto = "#fff", tam = 52, children }) => (
  <div style={{ background: cor, color: texto, fontFamily: fonteTitulo, fontSize: tam, padding: "12px 34px 14px", borderRadius: 22, border: "6px solid #fff", boxShadow: `0 8px 0 rgba(37,22,64,.28)`, whiteSpace: "nowrap" }}>{children}</div>
);
const Sombra: React.FC<{ x: number; w: number }> = ({ x, w }) => <ellipse cx={x} cy={CHAO + 22} rx={w} ry={20} fill={C.escuro} opacity={0.22} />;

/** Teste de movimento (mudo): 2 exercícios com o músculo aceso */
export const Teste: React.FC = () => {
  const f = useCurrentFrame();
  const cena = f < 60 ? 0 : f < 180 ? 1 : f < 300 ? 2 : 3;
  const t = repeticao(f - 60);
  const rep = Math.floor((f - (cena === 2 ? 180 : 60)) / 60) + 1;
  return (
    <AbsoluteFill>
      <Tela>
        <Sala />
        {cena === 0 && <><g transform={`translate(700 ${CHAO}) scale(1.0)`}><Sofazao f={f} /></g><Sombra x={330} w={170} /><g transform={`translate(330 ${CHAO + 18}) scale(1.12)`}><NinaFrente gesto="oi" f={f} /></g></>}
        {cena === 1 && <><Sombra x={560} w={440} /><g transform={`translate(130 ${CHAO + 18}) scale(1.22)`}><NinaLado pose={flexao(t)} f={f} aceso={["triceps", "peito"]} humor={t > 0.5 ? "forca" : "foco"} /></g></>}
        {cena === 2 && <><Sombra x={560} w={220} /><g transform={`translate(560 ${CHAO + 18}) scale(1.06)`}><NinaLado pose={agachamento(t)} f={f} aceso={["quadriceps", "gluteo"]} humor={t > 0.5 ? "forca" : "foco"} /></g></>}
        {cena === 3 && <><g transform={`translate(720 ${CHAO}) scale(0.95)`}><Sofazao f={f} humor="derrotado" /></g><Sombra x={330} w={170} /><g transform={`translate(330 ${CHAO + 18 - Math.abs(Math.sin(f / 5)) * 50}) scale(1.12)`}><NinaFrente gesto="vibra" f={f} humor="pisca" /></g></>}
      </Tela>
      {(cena === 1 || cena === 2) && (
        <div style={{ position: "absolute", top: 210, width: "100%", display: "flex", flexDirection: "column", alignItems: "center", gap: 16 }}>
          <Etiqueta cor={C.violeta}>{cena === 1 ? "FLEXÃO" : "AGACHAMENTO"}</Etiqueta>
          <div style={{ fontFamily: fonteTitulo, fontSize: 130, color: C.coral, WebkitTextStroke: "16px #fff", paintOrder: "stroke fill", transform: `scale(${interpolate((f - 60) % 60, [0, 8], [1.35, 1], { extrapolateRight: "clamp" })})` }}>x{rep}</div>
        </div>
      )}
    </AbsoluteFill>
  );
};

/** Folha de apresentação da personagem, 1600x1500 */
export const Folha: React.FC = () => {
  const gestos: [Gesto, Humor, Musculo[]][] = [["oi", "feliz", []], ["forte", "forca", ["biceps"]], ["cintura", "foco", ["abdomen"]]];
  return (
    <AbsoluteFill style={{ background: C.creme }}>
      <Tela w={1600} h={1500}>
        <rect width={1600} height={1500} fill={C.creme} /><rect y={800} width={1600} height={110} fill={C.parede} /><rect y={1330} width={1600} height={170} fill={C.parede} />
        {gestos.map(([g, h, m], i) => <g key={g} transform={`translate(${200 + i * 330} 870) scale(0.82)`}><NinaFrente gesto={g} humor={h} f={12} aceso={m} /></g>)}
        <g transform="translate(1310 870) scale(0.78)"><Sofazao f={10} /></g>
        <g transform="translate(50 1400) scale(0.75)"><NinaLado pose={flexao(0)} f={4} aceso={["triceps"]} /></g>
        <g transform="translate(640 1400) scale(0.75)"><NinaLado pose={flexao(1)} f={4} aceso={["triceps", "peito"]} humor="forca" /></g>
        <g transform="translate(1420 1400) scale(0.72)"><NinaLado pose={agachamento(1)} f={4} aceso={["quadriceps", "gluteo"]} humor="forca" /></g>
      </Tela>
      <div style={{ position: "absolute", left: 1010, width: 600, top: 80, display: "flex", flexDirection: "column", alignItems: "center", gap: 14 }}>
        <div style={{ fontFamily: fonteTitulo, fontSize: 92, lineHeight: 0.95, color: C.violeta, textAlign: "center" }}>NINA <span style={{ color: C.coral }}>e o</span><br />SOFAZÃO</div>
        <div style={{ display: "flex", gap: 12 }}>{[C.violeta, C.coral, C.lima, C.petroleo, C.escuro].map((c) => <div key={c} style={{ width: 62, height: 62, borderRadius: 18, background: c, border: "5px solid #fff" }} />)}</div>
      </div>
    </AbsoluteFill>
  );
};

/** Foto de perfil 1080x1080 (aparece em círculo) */
export const Perfil: React.FC = () => (
  <AbsoluteFill>
    <Tela h={1080}>
      <rect width={1080} height={1080} fill={C.lima} /><circle cx={540} cy={560} r={430} fill="#DDF97A" />
      <g transform="translate(540 1840) scale(1.98)"><NinaFrente gesto="forte" f={0} /></g>
    </Tela>
  </AbsoluteFill>
);

/** Capa do Reel 1080x1920. O perfil mostra só o miolo (y 240 a 1680). */
export type CapaProps = { selo: string; linha1: string; linha2: string; exercicio: "flexao" | "agachamento"; musculos: Musculo[]; fundo: string };
export const Capa: React.FC<CapaProps> = ({ selo, linha1, linha2, exercicio, musculos, fundo }) => {
  const tam = (s: string) => Math.min(210, 1480 / Math.max(5, s.length));
  return (
    <AbsoluteFill style={{ background: fundo }}>
      <Tela>
        {Array.from({ length: 14 }, (_, i) => <path key={i} transform={`rotate(${i * 25.7} 540 1180)`} d="M540 1180 L440 -500 H640 Z" fill="#fff" opacity={0.07} />)}
        <ellipse cx={540} cy={1440} rx={500} ry={74} fill={C.escuro} opacity={0.25} />
        <g transform={exercicio === "flexao" ? "translate(110 1440) scale(1.27)" : "translate(590 1440) scale(1.3)"}>
          <NinaLado pose={exercicio === "flexao" ? flexao(0.25) : agachamento(1)} f={4} aceso={musculos} humor="forca" />
        </g>
      </Tela>
      <div style={{ position: "absolute", top: 300, width: "100%", display: "flex", flexDirection: "column", alignItems: "center", textAlign: "center" }}>
        <Etiqueta cor={C.escuro} tam={60}>{selo}</Etiqueta>
        {[linha1, linha2].map((l, i) => <div key={i} style={{ fontFamily: fonteTitulo, fontSize: tam(l), lineHeight: 1.04, marginTop: i ? 0 : 26, color: i ? C.lima : "#fff", WebkitTextStroke: `22px ${C.escuro}`, paintOrder: "stroke fill" }}>{l}</div>)}
      </div>
      <div style={{ position: "absolute", top: 1560, width: "100%", textAlign: "center", fontFamily: fonteTexto, fontWeight: 900, fontSize: 46, color: "#fff" }}>{ARROBA}</div>
    </AbsoluteFill>
  );
};
