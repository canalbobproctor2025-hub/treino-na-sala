import React from "react";
import { AbsoluteFill, Audio, Img, interpolate, staticFile, useCurrentFrame } from "remotion";
import { Etiqueta } from "./Artes";
import { alto, EX } from "./biblioteca";
import { Corpinho, HumorParte, Parte } from "./Corpinho";
import { Degrades } from "./corpo";
import { Balao, Cartao, Entra, Legenda, Numero, Topo } from "./Desafio";
import { Gesto, Humor, Musculo, NinaFrente } from "./Nina";
import { Palco } from "./Palco";
import { CHAO, Sala } from "./Sala";
import { Sofazao } from "./Sofazao";
import { ARROBA, C, fonteTexto, fonteTitulo } from "./tema";

/** Cena descrita em dados. `em`, `bem`, `em2` = começo de uma palavra falada na cena: o elemento aparece nessa hora. */
export type Cena = {
  t: "ex" | "nina" | "parte" | "duo" | "barras" | "numero" | "lista" | "fim"; n: string;
  ex?: string; ex2?: string; em2?: string; aceso?: Musculo[]; humor?: string; ciclo?: number; ritmo?: boolean; crono?: boolean; conta?: boolean;
  top?: string; cor?: keyof typeof C; num?: string; nota?: string; em?: string; marca?: "certo" | "erro";
  semana?: [number, string]; gesto?: Gesto; gesto2?: Gesto; sofa?: "folgado" | "bravo" | "derrotado" | "susto"; balao?: string; bem?: string; ebook?: boolean;
  parte?: Parte; humor2?: string; a?: [string, string]; b?: [string, string];
  itens?: ([string, number, string] | string)[]; ems?: string[]; txt?: string; fonte?: string; noite?: boolean; festa?: boolean;
};
export type CapaR = { selo: string; l1: string; l2: string; ex?: string; parte?: Parte; humor?: string; fundo: keyof typeof C };
export type ReelProps = { nome: string; cenas: Cena[]; capa: CapaR; legenda: string; tema: number; festa?: boolean; audio?: string; inicios?: number[]; total?: number; palavras?: [string, number, number][]; musica?: string };

const lim = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const TEMAS: [string, string, string][] = [["#FFF1E3", "#FFD9C2", "#B79BFF"], ["#EAF7F4", "#BFE7DF", "#FFB3A8"], ["#F1EBFF", "#D5C6FF", "#C9F23A"], ["#FFF7D6", "#FFE49A", "#7ED8CE"], ["#E8F3FF", "#BBDDFF", "#FFC9A8"]];
const EX0 = CHAO + 18;
const liso = (s: string) => s.toLowerCase().normalize("NFD").replace(/[^a-z0-9]/g, "");


const Visual: React.FC<{ c: Cena; f: number; d: number; q: (em: string | undefined, padrao: number) => number; fala: number; i: number; tema: number; festa?: boolean }> = ({ c, f, d, q, fala, i, tema, festa }) => {
  const cor = C[c.cor ?? (["violeta", "coral", "petroleo"] as const)[i % 3]];
  const z = (i === 0 ? interpolate(f, [0, 14], [1.35, 1.03], lim) : interpolate(f, [0, 8], [1.07, 1], lim)) + (i % 2 ? 0.035 * (1 - f / Math.max(1, d)) : 0.035 * (f / Math.max(1, d)));
  const troca = c.ex2 ? f >= q(c.em2, d / 2) : false;
  const ex = troca ? c.ex2! : c.ex;
  const eAlto = ex ? alto(ex) : true;
  const bemF = q(c.bem, Math.min(20, d / 3)), notaF = q(c.em, Math.min(18, d / 3));
  const sofaBg = !!c.sofa && !(ex && EX[ex].sofa);
  const comTexto = !!(c.top || c.num || c.nota || c.semana);
  const enc = ex && eAlto && comTexto ? 0.9 : 1;
  const ciclo = c.ciclo ?? (ex ? EX[ex].ciclo : undefined) ?? 58;
  const dentro = c.ex && troca ? f - q(c.em2, d / 2) : f;
  const svg = (filhos: React.ReactNode, moveis = true) => (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{ position: "absolute", inset: 0 }}><Degrades />
      <g transform={`translate(540 1130) scale(${z}) translate(-540 -1130)`}><Sala cores={TEMAS[tema % TEMAS.length]} noite={c.noite} festa={festa || c.festa} moveis={moveis} />{filhos}</g></svg>
  );
  const sofaAt = (x: number, e: number) => <g transform={`translate(${x} ${CHAO - 30}) scale(${e})`}><Sofazao f={f} humor={c.sofa} fala={c.balao && f > bemF && f < bemF + 40 ? Math.abs(Math.sin(f / 2.5)) : 0} /></g>;
  const figura = ex && (() => {
    const x = EX[ex], e = x.e * enc;
    const px = sofaBg && eAlto ? 330 : eAlto ? x.x : x.x + (1 - enc) * 200;
    return <g transform={`translate(${px} ${EX0}) scale(${e})`}><Palco ex={ex} f={dentro} ciclo={ciclo} aceso={c.aceso ?? (c.marca === "erro" ? [] : undefined)} humor={c.humor as Humor | undefined} /></g>;
  })();
  const reps = Math.floor(dentro / ciclo) + 1;
  const topo = (
    <Topo top={215}>
      {c.semana && <Entra f={f}><Etiqueta cor={cor} tam={60}>SEMANA {c.semana[0]}</Etiqueta></Entra>}
      {c.top && <Entra f={f}><Etiqueta cor={cor} tam={c.top.length > 22 ? 48 : c.top.length > 17 ? 56 : 64}>{c.top}</Etiqueta></Entra>}
      {c.semana && <Entra f={f} de={6}><div style={{ display: "flex", gap: 22, alignItems: "center" }}><Numero tam={104}>{c.semana[1]}</Numero></div></Entra>}
      {c.semana && <div style={{ display: "flex", gap: 10, marginTop: -6 }}>{[1, 2, 3, 4].map((k) => <div key={k} style={{ width: 70, height: 22, borderRadius: 11, border: "4px solid #fff", background: k <= c.semana![0] ? C.limaEscuro : "#D9C6BB" }} />)}</div>}
      {c.num && <Entra f={f} de={4}><Numero tam={c.num.length > 9 ? 92 : 122}>{c.num}</Numero></Entra>}
      {c.conta && <Numero tam={eAlto ? 120 : 150} cor={C.violeta}>{reps}</Numero>}
      {c.crono && <Numero tam={eAlto ? 120 : 150} cor={C.violeta}>{Math.floor(dentro / 30) + 1}s</Numero>}
      {c.nota && f >= notaF && <Entra f={f} de={notaF}><Etiqueta cor={c.marca === "erro" ? C.errado : c.marca === "certo" ? C.certo : C.escuro} tam={c.nota.length > 26 ? 38 : 46}>{c.marca === "erro" ? "✗ " : c.marca === "certo" ? "✓ " : ""}{c.nota}</Etiqueta></Entra>}
    </Topo>
  );
  const moldura = c.marca && c.t === "ex" ? <div style={{ position: "absolute", inset: 0, border: `18px solid ${c.marca === "erro" ? C.errado : C.certo}`, opacity: 0.9 }} /> : null;

  if (c.t === "ex") return <>{svg(<>{sofaBg && sofaAt(eAlto ? 790 : 760, eAlto ? 0.72 : 0.62)}{figura}</>, !EX[ex!].parede)}{topo}{moldura}
    {c.balao && <Balao x={EX[ex!].sofa === "frente" ? 830 : EX[ex!].sofa === "tras" ? 290 : 770} y={EX[ex!].sofa === "frente" ? 800 : EX[ex!].sofa ? 850 : eAlto ? 1010 : 1040} f={f} de={bemF}>{c.balao}</Balao>}</>;

  if (c.t === "nina" || c.t === "fim") {
    const fim = c.t === "fim", sf = c.sofa ?? (fim ? "derrotado" : undefined), g2 = c.gesto2 && f > d / 2 ? c.gesto2 : c.gesto ?? (fim ? "vibra" : "cintura");
    const salva = q(c.em, 4), segue = q(c.bem, d * 0.5);
    const pulo = g2 === "vibra" && !c.ebook ? Math.abs(Math.sin(f / 5)) * 34 : 0;
    const nx = sf ? 300 : 540;
    return <>{svg(<>{sf && <g transform={`translate(745 ${CHAO + 4}) scale(0.95)`}><Sofazao f={f} humor={sf} fala={c.balao && !fim && f > bemF && f < bemF + 45 ? Math.abs(Math.sin(f / 2.5)) : 0} /></g>}<ellipse cx={nx} cy={CHAO + 24} rx={150} ry={20} fill={C.escuro} opacity={0.2} /><g transform={`translate(${nx} ${EX0 - pulo}) scale(${c.ebook ? 0.8 : 1})`}><NinaFrente gesto={g2} f={f} humor={(c.humor as Humor) ?? "feliz"} fala={fala} /></g></>)}
      {fim && c.ebook ? <><Topo top={205}><Entra f={f}><Etiqueta cor={C.coral} tam={(c.top ?? "").length > 20 ? 48 : 58}>{c.top ?? "SALVE ESTE REEL"}</Etiqueta></Entra>
        <Entra f={f} de={salva}><div style={{ display: "flex", alignItems: "center", gap: 30, background: "#fff", borderRadius: 34, border: `8px solid ${C.violeta}`, padding: "14px 34px 14px 18px", boxShadow: "0 12px 0 rgba(37,22,64,.25)", transform: `scale(${1 + 0.018 * Math.sin(f / 6)})` }}>
          <Img src={staticFile("ebook-capa.jpg")} style={{ height: 232, borderRadius: 12, transform: "rotate(-3deg)", boxShadow: "0 8px 18px rgba(37,22,64,.4)" }} />
          <div style={{ textAlign: "center", fontFamily: fonteTitulo, color: C.escuro, lineHeight: 1.06 }}><div style={{ fontSize: 40, color: C.petroleoEscuro }}>EBOOK</div><div style={{ fontSize: 52 }}>30 DIAS<br />CONTRA O SOFÁ</div><div style={{ fontSize: 56, background: C.lima, borderRadius: 16, padding: "4px 24px 8px", marginTop: 10 }}>LINK NA BIO</div></div>
        </div></Entra></Topo>
        <Topo top={1335}><Entra f={f} de={Math.round(d * 0.3)}><Etiqueta cor={C.violeta} tam={44}>SIGA {ARROBA}</Etiqueta></Entra></Topo></>
        : fim ? <Topo><Entra f={f} de={salva}><Etiqueta cor={C.coral} tam={(c.top ?? "").length > 20 ? 52 : 62}>{c.top ?? "SALVE ESTE REEL"}</Etiqueta></Entra><Entra f={f} de={segue}><Etiqueta cor={C.violeta} tam={58}>SIGA {ARROBA}</Etiqueta></Entra></Topo> : topo}
      {c.balao && <Balao x={765} y={965} f={f} de={fim ? (c.ebook ? Math.round(d * 0.45) : segue + 12) : bemF}>{c.balao}</Balao>}</>;
  }
  if (c.t === "parte") { const h = (c.humor2 && f > q(c.em2, d / 2) ? c.humor2 : c.humor ?? "feliz") as HumorParte; const px = c.sofa ? 330 : 540; return <>
    {svg(<>{c.sofa && sofaAt(775, 0.82)}<ellipse cx={px} cy={CHAO + 24} rx={170} ry={22} fill={C.escuro} opacity={0.2} /><g transform={`translate(${px} ${EX0}) scale(${c.sofa ? 1.0 : 1.18})`}><Corpinho parte={c.parte!} f={f} humor={h} fala={fala} /></g></>)}{topo}
    {c.balao && <Balao x={c.sofa ? 790 : 790} y={c.sofa ? 1000 : 760} f={f} de={bemF}>{c.balao}</Balao>}</>; }
  if (c.t === "duo") { const vira = q(c.em2, d / 2), b = f >= vira; return <>{svg(null, false)}{topo}
    <div style={{ position: "absolute", top: 560, width: "100%", display: "flex", justifyContent: "center", gap: 22 }}>{[c.a!, c.b!].map(([e, rot], k) => {
      const x = EX[e], al = alto(e) || e.startsWith("agacha") || e.startsWith("err"), ativo = (k === 1) === b, esc = al ? 0.62 : 0.6;
      return <div key={k} style={{ transform: `scale(${k === 1 && !b ? 0.9 : ativo ? 1.02 : 0.94})`, opacity: k === 1 && !b ? 0.25 : ativo ? 1 : 0.6, width: 500, background: "#fff", borderRadius: 38, border: `12px solid ${k ? C.certo : C.errado}`, textAlign: "center", overflow: "hidden" }}>
        <svg width={476} height={560} viewBox="0 0 476 560"><Degrades /><rect y={490} width={476} height={70} fill="#F0E6F8" /><g transform={`translate(${al ? 238 + (x.x - 540) * 0.5 : 36 + (x.x - 110) * 0.5} 500) scale(${al ? esc : 0.56})`}><Palco ex={e} f={k === 1 && !b ? 0 : f} aceso={k ? undefined : []} /></g></svg>
        <div style={{ fontFamily: fonteTitulo, fontSize: rot.length > 13 ? 40 : 48, color: k ? C.certo : C.errado, padding: "4px 0 16px" }}>{k ? "✓" : "✗"} {rot}</div></div>; })}</div></>; }
  const apoio = c.ex ? figura : c.parte ? <g transform={`translate(540 ${EX0}) scale(0.86)`}><Corpinho parte={c.parte} f={f} humor={(c.humor as HumorParte) ?? "feliz"} fala={fala} /></g> : <g transform={`translate(540 ${CHAO}) scale(0.95)`}><Sofazao f={f} humor={c.sofa ?? "susto"} /></g>;
  if (c.t === "barras") { const its = c.itens as [string, number, string][], mx = Math.max(...its.map((x) => x[1])); return <>{svg(apoio)}
    <Topo top={205}><Entra f={f}><Cartao w={880}><div style={{ fontSize: 42, textAlign: "center", lineHeight: 1.15 }}>{c.top}</div>
      {its.map(([nome, v, rot], k) => { const de = q(c.ems?.[k], 12 + k * 30), p = interpolate(f, [de, de + 20], [0, 1], lim), cc = [C.coral, C.petroleo, C.violeta][k % 3]; return <div key={k} style={{ marginTop: 14, opacity: f < de ? 0.25 : 1 }}><div style={{ display: "flex", justifyContent: "space-between", alignItems: "flex-end", fontSize: 38 }}><span>{nome}</span><span style={{ fontFamily: fonteTitulo, fontSize: 62, lineHeight: 1, color: cc }}>{p > 0.5 ? rot : ""}</span></div><div style={{ height: 34, borderRadius: 17, background: "#F0E6F8", overflow: "hidden", marginTop: 6 }}><div style={{ width: `${(v / mx) * 100 * p}%`, height: "100%", borderRadius: 17, background: cc }} /></div></div>; })}
      <div style={{ fontSize: 25, opacity: 0.6, marginTop: 16, textAlign: "center" }}>{c.fonte}</div></Cartao></Entra></Topo></>; }
  if (c.t === "numero") { const de = Math.min(q(c.em, 4), d * 0.45); return <>{svg(apoio)}
    <Topo top={205}><Entra f={f}><Cartao w={860}><div style={{ fontSize: 38, textAlign: "center" }}>{c.top}</div>
      <div style={{ fontFamily: fonteTitulo, fontSize: c.num!.length > 8 ? 110 : 150, lineHeight: 1.08, color: C.coral, textAlign: "center", opacity: f < de ? 0 : 1, transform: `scale(${interpolate(f, [de, de + 5, de + 10], [0.5, 1.12, 1], lim)})` }}>{c.num}</div>
      <div style={{ fontSize: 36, textAlign: "center", lineHeight: 1.15 }}>{c.txt}</div><div style={{ fontSize: 25, opacity: 0.6, marginTop: 14, textAlign: "center" }}>{c.fonte}</div></Cartao></Entra></Topo></>; }
  const its = c.itens as string[];
  return <>{svg(<g transform={`translate(540 ${CHAO}) scale(0.8)`}><Sofazao f={f} humor={c.sofa ?? "susto"} /></g>)}
    <Topo top={200}><Entra f={f}><Cartao w={880}><div style={{ fontFamily: fonteTitulo, fontSize: 56, color: cor, textAlign: "center", marginBottom: 6 }}>{c.top}</div>
      {its.map((t, k) => { const de = q(c.ems?.[k], ((d - 30) / its.length) * k + 6), on = f >= de; return <div key={k} style={{ display: "flex", alignItems: "center", gap: 20, marginTop: 14, opacity: on ? 1 : 0.18, transform: `translateX(${interpolate(f, [de, de + 7], [-26, 0], lim)}px)` }}><div style={{ width: 62, height: 62, borderRadius: 20, background: on ? C.limaEscuro : "#D9C6BB", color: "#fff", fontFamily: fonteTitulo, fontSize: 42, display: "flex", alignItems: "center", justifyContent: "center", flex: "none" }}>{k + 1}</div><div style={{ fontFamily: fonteTexto, fontWeight: 900, fontSize: t.length > 30 ? 38 : 44, lineHeight: 1.08 }}>{t}</div></div>; })}</Cartao></Entra></Topo></>;
};

export const Reel: React.FC<ReelProps> = ({ cenas, tema, festa, audio, inicios = [], total = 300, palavras = [], musica = "musica/trilha-02.mp3" }) => {
  const f = useCurrentFrame();
  const i = Math.max(0, inicios.findLastIndex((x) => f >= x)), c = cenas[i];
  const ini = inicios[i] ?? 0, d = (inicios[i + 1] ?? total) - ini;
  const base = cenas.slice(0, i).reduce((s, x) => s + x.n.split(/\s+/).filter(Boolean).length, 0);
  const minhas = palavras.slice(base, base + c.n.split(/\s+/).filter(Boolean).length);
  const q = (em: string | undefined, padrao: number) => { if (!em) return padrao; const k = minhas.findIndex(([p]) => liso(p).startsWith(liso(em))); return k < 0 ? padrao : Math.max(6, Math.min(minhas[k][1] - ini, d - 55)); }; // nunca nos últimos 1,8 s: precisa dar tempo de ler
  const falando = palavras.some(([, a, b]) => f >= a && f < b);
  const passa = i > 0 && f - ini < 7 ? interpolate(f - ini, [0, 7], [-10, 110], lim) : null;
  return (
    <AbsoluteFill style={{ background: C.creme }}>
      <Visual c={c} f={f - ini} d={d} q={q} fala={falando ? Math.abs(Math.sin(f / 2.3)) : 0} i={i} tema={tema} festa={festa} />
      {passa !== null && <div style={{ position: "absolute", top: -100, bottom: -100, width: 260, left: `${passa}%`, transform: "skewX(-12deg)", background: `linear-gradient(90deg, transparent, ${[C.lima, C.coral, C.violeta][i % 3]} 40%, #fff)`, opacity: 0.85 }} />}
      <Legenda palavras={palavras} f={f} ini={ini} />
      <div style={{ position: "absolute", left: 0, top: 0, height: 12, width: `${(f / total) * 100}%`, background: C.coral }} />
      {audio && <Audio src={staticFile(audio)} />}
      <Audio src={staticFile(musica)} loop volume={(k) => 0.11 * interpolate(k, [total - 40, total - 2], [1, 0], lim)} />
    </AbsoluteFill>
  );
};

export const CapaReel: React.FC<ReelProps> = ({ capa }) => {
  const tam = (s: string) => Math.min(200, 1560 / Math.max(6, s.length));
  const x = capa.ex ? EX[capa.ex] : null, al = capa.ex ? alto(capa.ex) : true, ag = capa.ex && /^(agacha|err)/.test(capa.ex);
  return (
    <AbsoluteFill style={{ background: C[capa.fundo] }}>
      <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{ position: "absolute", inset: 0 }}><Degrades />
        {Array.from({ length: 14 }, (_, i) => <path key={i} transform={`rotate(${i * 25.7} 540 1180)`} d="M540 1180 L440 -500 H640 Z" fill="#fff" opacity={0.08} />)}
        <ellipse cx={540} cy={1440} rx={500} ry={74} fill={C.escuro} opacity={0.25} />
        {x && <g transform={`translate(${x.x} 1440) scale(${al ? 0.8 : ag ? 1.0 : x.e})`}><Palco ex={capa.ex!} f={4} t={al && !x.parado ? 0.7 : ag ? 1 : 0.4} humor={capa.humor as Humor | undefined} /></g>}
        {capa.parte && <g transform="translate(540 1450) scale(0.98)"><Corpinho parte={capa.parte} f={26} humor={(capa.humor as HumorParte) ?? "feliz"} /></g>}
      </svg>
      <div style={{ position: "absolute", top: 285, width: "100%", display: "flex", flexDirection: "column", alignItems: "center", textAlign: "center" }}>
        <Etiqueta cor={C.escuro} tam={54}>{capa.selo}</Etiqueta>
        {[capa.l1, capa.l2].map((l, i) => <div key={i} style={{ fontFamily: fonteTitulo, fontSize: tam(l), lineHeight: 1.04, marginTop: i ? 0 : 20, color: i ? C.lima : "#fff", WebkitTextStroke: `22px ${C.escuro}`, paintOrder: "stroke fill" }}>{l}</div>)}
      </div>
      <div style={{ position: "absolute", top: 1560, width: "100%", textAlign: "center", fontFamily: fonteTexto, fontWeight: 900, fontSize: 46, color: "#fff" }}>{ARROBA}</div>
    </AbsoluteFill>
  );
};
