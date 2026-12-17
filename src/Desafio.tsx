import React from "react";
import { AbsoluteFill, Audio, interpolate, spring, staticFile, useCurrentFrame } from "remotion";
import { Etiqueta } from "./Artes";
import { capsula, Degrades, mix, P } from "./corpo";
import { flexao, flexaoJoelho, flexaoSofa, prancha, repeticao } from "./exercicios";
import { Musculo, NinaFrente, NinaLado, PoseLado } from "./Nina";
import { CHAO, Sala } from "./Sala";
import { Sofazao, SofazaoLado } from "./Sofazao";
import { C, FPS, fonteTexto, fonteTitulo } from "./tema";

export type Roteiro = { nome: string; narracao: string[]; legenda: string; audio?: string; inicios?: number[]; total?: number; palavras?: [string, number, number][]; musica?: string };
const lim = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const pop = (f: number, de = 0) => spring({ frame: f - de + (de <= 0 ? 7 : 0), fps: FPS, config: { damping: 12, stiffness: 170 } });
const EX = CHAO + 18;

export const Entra: React.FC<{ f: number; de?: number; children: React.ReactNode }> = ({ f, de = 0, children }) => f < de ? null : <div style={{ transform: `scale(${pop(f, de)})` }}>{children}</div>;
export const Topo: React.FC<{ top?: number; children: React.ReactNode }> = ({ top = 225, children }) => (
  <div style={{ position: "absolute", top, width: "100%", display: "flex", flexDirection: "column", alignItems: "center", gap: 20 }}>{children}</div>
);
export const Numero: React.FC<{ tam?: number; cor?: string; children: React.ReactNode }> = ({ tam = 120, cor = C.coral, children }) => (
  <div style={{ fontFamily: fonteTitulo, fontSize: tam, lineHeight: 1, color: cor, WebkitTextStroke: `${tam / 7}px #fff`, paintOrder: "stroke fill" }}>{children}</div>
);
export const Balao: React.FC<{ x: number; y: number; f: number; de?: number; children: React.ReactNode }> = ({ x, y, f, de = 8, children }) => f < de ? null : (
  <div style={{ position: "absolute", left: x, top: y, transform: `translate(-50%, -100%) scale(${pop(f, de)}) rotate(-3deg)`, transformOrigin: "50% 100%" }}>
    <div style={{ background: "#fff", border: `7px solid ${C.escuro}`, borderRadius: 34, padding: "14px 30px", fontFamily: fonteTitulo, fontSize: 52, color: C.escuro, whiteSpace: "nowrap" }}>{children}</div>
    <svg width={50} height={36} style={{ display: "block", margin: "-8px auto 0" }}><path d="M6 0 L25 32 L44 0" fill="#fff" stroke={C.escuro} strokeWidth={7} /></svg>
  </div>
);
export const Cartao: React.FC<{ w?: number; children: React.ReactNode }> = ({ w = 820, children }) => (
  <div style={{ width: w, background: "#fff", borderRadius: 40, padding: "30px 40px", boxShadow: "0 14px 0 rgba(37,22,64,.18)", fontFamily: fonteTexto, fontWeight: 900, color: C.escuro }}>{children}</div>
);

/** Calendário da semana + séries + nível */
const Semana: React.FC<{ n: number; dias: string; series: string; f: number; cor: string }> = ({ n, dias, series, f, cor }) => (
  <Topo top={215}>
    <Entra f={f}><Etiqueta cor={cor} tam={64}>SEMANA {n}</Etiqueta></Entra>
    <Entra f={f} de={10}>
      <div style={{ display: "flex", gap: 26, alignItems: "center" }}>
        <div style={{ width: 190, borderRadius: 26, overflow: "hidden", background: "#fff", boxShadow: "0 8px 0 rgba(37,22,64,.2)", textAlign: "center", fontFamily: fonteTitulo }}>
          <div style={{ background: cor, color: "#fff", fontSize: 30, padding: "6px 0" }}>DIAS</div><div style={{ fontSize: 60, color: C.escuro, padding: "8px 0 14px" }}>{dias}</div>
        </div>
        <div><Numero tam={124}>{series}</Numero>
          <div style={{ display: "flex", gap: 10, marginTop: 14, justifyContent: "center" }}>{[1, 2, 3, 4].map((k) => <div key={k} style={{ width: 58, height: 22, borderRadius: 11, border: "4px solid #fff", background: k <= n ? C.limaEscuro : "#D9C6BB" }} />)}</div></div>
      </div>
    </Entra>
  </Topo>
);

const Cena: React.FC<{ f: number; zoom?: number; cx?: number; cy?: number; children: React.ReactNode }> = ({ f, zoom = 1, cx = 540, cy = 1150, children }) => {
  const z = zoom * interpolate(f, [0, 9], [1.09, 1], lim) + f * 0.00012;
  return <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{ position: "absolute", inset: 0 }}><Degrades /><g transform={`translate(${cx} ${cy}) scale(${z}) translate(${-cx} ${-cy})`}>{children}</g></svg>;
};
const Sombra: React.FC<{ x: number; w: number }> = ({ x, w }) => <ellipse cx={x} cy={CHAO + 24} rx={w} ry={20} fill={C.escuro} opacity={0.2} />;
const Lado: React.FC<{ pose: PoseLado; f: number; aceso?: Musculo[]; humor?: "foco" | "forca" | "susto"; x?: number; e?: number }> = ({ pose, f, aceso, humor = "foco", x = 130, e = 1.22 }) => (
  <g transform={`translate(${x} ${EX}) scale(${e})`}><NinaLado pose={pose} f={f} aceso={aceso} humor={humor} /></g>
);

/** Vista de cima para mostrar o ângulo do cotovelo */
const DeCima: React.FC<{ certo: boolean; f: number }> = ({ certo, f }) => {
  const b = (l: number): P => certo ? [l * 112, 34] : [l * 146, -62];
  const dor = !certo ? 1 + Math.sin(f / 4) * 0.16 : 0;
  return (
    <svg width={428} height={520} viewBox="-190 -190 380 462">
      <Degrades />
      {[-1, 1].map((l) => <g key={l}><path d={capsula([l * 50, -62], b(l), 29, 22)} fill="url(#pele)" /><circle cx={b(l)[0] + l * 4} cy={b(l)[1] - 24} r={21} fill={C.peleLuz} /></g>)}
      <path d="M-62 -84 Q0 -104 62 -84 Q66 -20 48 30 H-48 Q-66 -20 -62 -84 Z" fill="url(#top)" /><path d="M-48 28 H48 L50 92 H-50 Z" fill="url(#pele)" /><path d="M-52 88 H52 Q66 160 52 230 H-52 Q-66 160 -52 88 Z" fill="url(#calca)" />
      <circle cx={0} cy={-122} r={48} fill={C.cabelo} /><path d="M-46 -138 Q0 -176 46 -138" stroke={C.lima} strokeWidth={14} fill="none" /><circle cx={0} cy={-112} r={26} fill={C.cabeloLuz} />
      {!certo && [-1, 1].map((l) => <circle key={l} cx={l * 56} cy={-62} r={34 * dor} fill="url(#brasa)" />)}
      {certo && [-1, 1].map((l) => <path key={l} d={`M${l * 64} 76 L${l * 132} 112 m${-l * 4} -30 l${l * 6} 30 l${-l * 30} 4`} stroke={C.certo} strokeWidth={12} fill="none" strokeLinecap="round" strokeLinejoin="round" />)}
    </svg>
  );
};

const Barra: React.FC<{ nome: string; v: number; cor: string; f: number; de: number }> = ({ nome, v, cor, f, de }) => {
  const k = interpolate(f, [de, de + 22], [0, 1], lim);
  return (
    <div style={{ marginTop: 14, opacity: f < de ? 0.25 : 1 }}>
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "flex-end", fontSize: 42 }}><span>{nome}</span><span style={{ fontFamily: fonteTitulo, fontSize: 74, lineHeight: 1, color: cor }}>{Math.round(v * k)}%</span></div>
      <div style={{ height: 40, borderRadius: 20, background: "#F0E6F8", overflow: "hidden", marginTop: 6 }}><div style={{ width: `${v * k}%`, height: "100%", borderRadius: 20, background: cor }} /></div>
    </div>
  );
};

/** Cada cena recebe f (frame dentro da cena), d (duração) e w (frame em que a palavra n da cena começa) */
type P1 = { f: number; d: number; w: (n: number) => number; falando: boolean };
const CENAS: React.FC<P1>[] = [
  // 1. gancho: treme e cai
  ({ f, w }) => {
    const cai = w(7) + 4;
    const t = f < cai ? mix(0.35, 0.72, interpolate(f, [0, cai], [0, 1], lim)) + Math.sin(f * 1.9) * 0.02 : interpolate(f, [cai, cai + 6], [0.72, 1.22], lim);
    const q = interpolate(f, [cai + 4, cai + 9, cai + 14], [0, 7, 0], lim);
    return <>
      <Cena f={f} zoom={interpolate(f, [0, 16], [1.5, 1.06], lim)} cx={640} cy={1230}><Sala tapete />
        <g transform={`translate(770 ${CHAO - 74}) scale(0.72)`}><Sofazao f={f} fala={f > cai ? Math.abs(Math.sin(f / 2.5)) : 0} /></g><Sombra x={540} w={430} />
        <g transform={`translate(0 ${q})`}><Lado pose={flexao(t)} f={f} humor={f > cai ? "susto" : "forca"} aceso={f > cai ? [] : ["triceps", "peito"]} x={110} /></g></Cena>
      <Topo top={240}><Entra f={f} de={-12}><Numero tam={112} cor={C.violeta}>NENHUMA</Numero></Entra><Entra f={f} de={-12}><Numero tam={150}>FLEXÃO?</Numero></Entra></Topo>
      <Balao x={770} y={950} f={f} de={cai + 8}>HAHAHA!</Balao>
    </>;
  },
  // 2. quanto do peso você empurra
  ({ f, w }) => <>
    <Cena f={f}><Sala moveis={false} /><Sombra x={540} w={430} />{f < w(12) ? <Lado pose={flexao(repeticao(f, 50))} f={f} aceso={["triceps", "peito"]} x={110} /> : <Lado pose={flexaoJoelho(repeticao(f, 50))} f={f} aceso={["triceps", "peito"]} x={70} />}</Cena>
    <Topo top={220}><Entra f={f}><Cartao><div style={{ fontSize: 44, textAlign: "center" }}>Quanto do seu peso você empurra</div>
      <Barra nome="No chão" v={64} cor={C.coral} f={f} de={w(4)} /><Barra nome="De joelhos" v={49} cor={C.petroleo} f={f} de={w(12)} />
      <div style={{ fontSize: 26, opacity: 0.6, marginTop: 18 }}>Fonte: Ebben e colegas, análise de variações de flexão</div></Cartao></Entra></Topo>
  </>,
  // 3. o sofá vai ajudar
  ({ f, w, falando }) => { const s = f > w(13); return <>
    <Cena f={f} zoom={s ? 1.12 : 1} cx={700}><Sala /><g transform={`translate(${730 + (s ? Math.sin(f * 1.6) * 5 : 0)} ${CHAO + 4})`}><Sofazao f={f} humor={s ? "susto" : "folgado"} /></g><Sombra x={270} w={160} />
      <g transform={`translate(270 ${EX}) scale(1.1)`}><NinaFrente gesto={f > w(6) ? "aponta" : "cintura"} f={f} humor="feliz" fala={falando ? Math.abs(Math.sin(f / 2.3)) : 0} /></g></Cena>
    <Topo><Entra f={f}><Etiqueta cor={C.violeta} tam={64}>SUBA DE NÍVEL</Etiqueta></Entra></Topo>
    <Balao x={760} y={930} f={f} de={w(13)}>EU?!</Balao></>; },
  // 4. semana 1
  ({ f, d, w }) => { const t = repeticao(f, 56); return <>
    <Cena f={f}><Sala moveis={false} /><g transform={`translate(70 ${EX}) scale(1.16)`}><g transform="translate(400 0)"><SofazaoLado f={f} peso={t} /></g></g>
      <path d={`M1012 0 V${CHAO - 92} H1080 V0 Z`} fill={C.paredeEscura} /><Lado pose={flexaoSofa(t)} f={f} aceso={["triceps", "peito"]} x={70} e={1.16} humor={t > 0.5 ? "forca" : "foco"} /></Cena>
    <Semana n={1} dias="1-7" series="3 x 8" cor={C.violeta} f={f} />
    {f > w(16) && <Topo top={690}><Entra f={f} de={w(16)}><Etiqueta cor={C.certo} tam={46}>SOFÁ ENCOSTADO NA PAREDE ✓</Etiqueta></Entra></Topo>}</>; },
  // 5. semana 2
  ({ f }) => { const t = interpolate(f % 100, [0, 60, 66, 90], [0, 1, 1, 0], lim); return <>
    <Cena f={f}><Sala /><Sombra x={540} w={420} /><Lado pose={flexaoJoelho(t)} f={f} aceso={["triceps", "peito"]} x={70} humor={t > 0.6 ? "forca" : "foco"} /></Cena>
    <Semana n={2} dias="8-14" series="3 x 8" cor={C.petroleo} f={f} />
    <Topo top={690}><Entra f={f} de={20}><Etiqueta cor={C.escuro} tam={46}>{f % 100 < 66 ? `DESCE... ${Math.min(2, Math.floor((f % 100) / 30) + 1)}s` : "SOBE!"}</Etiqueta></Entra></Topo></>; },
  // 6. cotovelo
  ({ f, w }) => { const c = f >= w(11); return <>
    <Cena f={f}><Sala moveis={false} /></Cena>
    <Topo top={230}><Entra f={f}><Etiqueta cor={C.coral} tam={64}>OLHA O COTOVELO</Etiqueta></Entra></Topo>
    <div style={{ position: "absolute", top: 560, width: "100%", display: "flex", justifyContent: "center", gap: 24 }}>
      {[false, true].map((k) => <div key={String(k)} style={{ transform: `scale(${pop(f, k ? w(11) : 0) * (c === k ? 1.04 : 0.94)})`, opacity: c && !k ? 0.55 : 1, background: "#fff", borderRadius: 40, border: `12px solid ${k ? C.certo : C.errado}`, padding: "16px 8px", textAlign: "center" }}>
        <DeCima certo={k} f={f} /><div style={{ fontFamily: fonteTitulo, fontSize: 56, color: k ? C.certo : C.errado }}>{k ? "✓ DIAGONAL" : "✗ ABERTO"}</div></div>)}
    </div></>; },
  // 7. semana 3
  ({ f, w }) => { const ini = w(5), ciclo = 150, k = Math.max(0, f - ini) % ciclo; const desce = k < 120; const t = desce ? k / 120 : 1 - (k - 120) / 30; return <>
    <Cena f={f}><Sala /><Sombra x={540} w={430} />{desce ? <Lado pose={flexao(t)} f={f} aceso={["triceps", "peito"]} x={110} humor={t > 0.5 ? "forca" : "foco"} /> : <Lado pose={flexaoJoelho(t)} f={f} x={110} />}</Cena>
    <Semana n={3} dias="15-21" series="3 x 5" cor={C.coral} f={f} />
    <Topo top={670}>{desce ? <Numero tam={150} cor={C.violeta}>{Math.min(4, Math.floor(k / 30) + 1)}</Numero> : <Etiqueta cor={C.escuro} tam={50}>JOELHOS PRA SUBIR</Etiqueta>}</Topo></>; },
  // 8. semana 4
  ({ f, w }) => { const p = w(9); const q = interpolate(f, [p, p + 26], [0, 1], lim); const t = repeticao(f, 46); return <>
    <Cena f={f}><Sala /><Sombra x={540} w={430} />{f < p ? <Lado pose={flexao(t)} f={f} aceso={["triceps", "peito"]} x={110} humor={t > 0.5 ? "forca" : "foco"} /> : <><Lado pose={prancha(q)} f={f} humor={q > 0.6 ? "forca" : "foco"} x={110} />
      {q > 0.4 && <path d={`M${110 + 326 * 1.22} ${CHAO - 340} v130 m-34 -38 l34 38 l34 -38`} stroke={C.errado} strokeWidth={20} fill="none" strokeLinecap="round" strokeLinejoin="round" />}</>}</Cena>
    <Semana n={4} dias="22-30" series="3 séries" cor={C.violeta} f={f} />
    {f >= p && <Topo top={690}><Entra f={f} de={p + 12}><Etiqueta cor={C.errado} tam={50}>QUADRIL CAIU? PARE ✗</Etiqueta></Entra></Topo>}</>; },
  // 9. estudo
  ({ f, w, falando }) => <>
    <Cena f={f} zoom={1}><Sala /><g transform={`translate(540 ${EX}) scale(0.86)`}><NinaFrente gesto={f > w(13) ? "forte" : "cintura"} f={f} humor="feliz" fala={falando ? Math.abs(Math.sin(f / 2.3)) : 0} /></g></Cena>
    <Topo top={200}><Entra f={f}><Cartao w={860}><div style={{ fontFamily: fonteTitulo, fontSize: 58, color: C.violeta, textAlign: "center" }}>ESTUDO DE 8 SEMANAS</div>
      <div style={{ display: "flex", justifyContent: "space-around", marginTop: 16, fontSize: 36, textAlign: "center", alignItems: "center" }}><div>Flexão<br />ajustada</div><div style={{ fontFamily: fonteTitulo, fontSize: 92, color: C.coral, transform: `scale(${pop(f, w(16))})` }}>≈</div><div>Supino<br />leve</div></div>
      <div style={{ fontSize: 34, marginTop: 14, textAlign: "center" }}>ganho parecido de força e músculo</div>
      <div style={{ fontSize: 25, opacity: 0.6, marginTop: 14, textAlign: "center" }}>Kikuchi e Nakazato, 2017 (18 homens, 2x por semana)</div></Cartao></Entra></Topo>
  </>,
  // 10. fechamento
  ({ f, w, falando }) => { const fim = w(11), pulo = f > fim ? Math.abs(Math.sin((f - fim) / 5)) * 40 : 0; return <>
    <Cena f={f}><Sala /><g transform={`translate(740 ${CHAO + 4}) scale(0.95)`}><Sofazao f={f} humor="derrotado" /></g><Sombra x={300} w={160} />
      <g transform={`translate(300 ${EX - pulo}) scale(1.1)`}><NinaFrente gesto={f > fim ? "vibra" : "cintura"} f={f} humor="feliz" fala={falando ? Math.abs(Math.sin(f / 2.3)) : 0} /></g></Cena>
    <Topo>{f < w(7) ? <Entra f={f}><Etiqueta cor={C.violeta} tam={64}>3X POR SEMANA</Etiqueta></Entra> : f < fim ? <Entra f={f} de={w(7)}><Etiqueta cor={C.errado} tam={64}>SENTIU DOR? PARE</Etiqueta></Entra>
      : <><Entra f={f} de={fim}><Etiqueta cor={C.coral} tam={64}>SALVE PRA COMEÇAR HOJE</Etiqueta></Entra><Entra f={f} de={w(16)}><Etiqueta cor={C.violeta} tam={58}>SIGA @treinonasala_</Etiqueta></Entra></>}</Topo>
    <Balao x={760} y={985} f={f} de={w(20)}>Volta aqui...</Balao></>; },
];

/** Legenda: até 3 palavras por vez, com a palavra falada em destaque */
export const Legenda: React.FC<{ palavras: [string, number, number][]; f: number; ini: number }> = ({ palavras, f, ini }) => {
  const grupos: [string, number, number][][] = [];
  for (const p of palavras) {
    const g = grupos[grupos.length - 1];
    const fecha = !g || g.length >= 3 || /[.!?,:]$/.test(g[g.length - 1][0]) || g.map((x) => x[0]).join(" ").length + p[0].length > 17;
    if (fecha) grupos.push([p]); else g.push(p);
  }
  const i = grupos.findIndex((g, k) => f >= g[0][1] - 1 && (k === grupos.length - 1 ? f < g[g.length - 1][2] + 14 : f < grupos[k + 1][0][1] - 1));
  if (i < 0) return null;
  const g = grupos[i];
  if (f >= ini && g[g.length - 1][1] < ini) return null; // não deixa a legenda passar para a próxima cena
  return (
    <div style={{ position: "absolute", top: 1450, width: "100%", display: "flex", justifyContent: "center" }}>
      <div style={{ background: "#fff", borderRadius: 24, padding: "10px 32px 14px", fontFamily: fonteTitulo, fontSize: 74, display: "flex", gap: 18, boxShadow: "0 8px 0 rgba(37,22,64,.25)", transform: `scale(${interpolate(f - g[0][1], [-1, 4], [0.9, 1], lim)})` }}>
        {g.map(([t, a], k) => <span key={k} style={{ color: f >= a - 1 && (k === g.length - 1 || f < g[k + 1][1] - 1) ? C.coral : C.escuro }}>{t.replace(/[.,:]$/, "")}</span>)}
      </div>
    </div>
  );
};

export const Desafio: React.FC<Roteiro> = ({ audio, inicios = [], total = 300, palavras = [], narracao, musica = "musica/trilha-02.mp3" }) => {
  const f = useCurrentFrame();
  const i = Math.max(0, inicios.findLastIndex((x) => f >= x));
  const ini = inicios[i] ?? 0, d = (inicios[i + 1] ?? total) - ini;
  const base = narracao.slice(0, i).join(" ").split(" ").filter(Boolean).length;
  const w = (n: number) => (palavras[base + n - 1]?.[1] ?? ini) - ini; // n = 1 é a primeira palavra da cena
  const falando = palavras.some(([, a, b]) => f >= a && f < b);
  const Atual = CENAS[i];
  return (
    <AbsoluteFill style={{ background: C.creme }}>
      <Atual f={f - ini} d={d} w={w} falando={falando} />
      <Legenda palavras={palavras} f={f} ini={ini} />
      <div style={{ position: "absolute", left: 0, top: 0, height: 12, width: `${(f / total) * 100}%`, background: C.coral }} />
      {audio && <Audio src={staticFile(audio)} />}
      <Audio src={staticFile(musica)} loop volume={(k) => 0.11 * interpolate(k, [total - 40, total - 2], [1, 0], lim)} />
    </AbsoluteFill>
  );
};
