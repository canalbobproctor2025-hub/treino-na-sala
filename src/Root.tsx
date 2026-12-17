import React from "react";
import { Composition, Still } from "remotion";
import { Capa, Folha, Perfil, Teste } from "./Artes";
import { Desafio, Roteiro } from "./Desafio";
import piloto from "../roteiros/piloto-flexao.json";
import { CapaReel, Reel, ReelProps } from "./Reel";
import { FolhaPartes } from "./Corpinho";
import { FolhaEx } from "./Palco";
import { C, FPS } from "./tema";

const vazio: ReelProps = { nome: "x", tema: 0, legenda: "", capa: { selo: "X", l1: "X", l2: "X", ex: "flexao", fundo: "petroleo" }, cenas: [{ t: "nina", n: "oi" }] };

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Teste" component={Teste} width={1080} height={1920} fps={FPS} durationInFrames={360} />
    <Composition id="Desafio" component={Desafio} width={1080} height={1920} fps={FPS} durationInFrames={300}
      defaultProps={piloto as unknown as Roteiro} calculateMetadata={({ props }) => ({ durationInFrames: props.total ?? 300 })} />
    <Still id="Folha" component={Folha} width={1600} height={1500} />
    <Composition id="Reel" component={Reel} width={1080} height={1920} fps={FPS} durationInFrames={300}
      defaultProps={vazio} calculateMetadata={({ props }) => ({ durationInFrames: props.total ?? 300 })} />
    <Still id="CapaReel" component={CapaReel} width={1080} height={1920} defaultProps={vazio} />
    <Still id="FolhaEx" component={FolhaEx} width={4000} height={4000} />
    <Still id="FolhaPartes" component={FolhaPartes} width={2400} height={1500} />
    <Still id="Perfil" component={Perfil} width={1080} height={1080} />
    <Still id="Capa" component={Capa} width={1080} height={1920}
      defaultProps={{ selo: "DESAFIO 30 DIAS", linha1: "FLEXÃO", linha2: "DO ZERO", exercicio: "flexao" as const, musculos: ["triceps" as const, "peito" as const], fundo: C.petroleo }} />
  </>
);
