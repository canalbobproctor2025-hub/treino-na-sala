import React from "react";
import { Composition, Still } from "remotion";
import { Capa, Folha, Perfil, Teste } from "./Artes";
import { Desafio, Roteiro } from "./Desafio";
import piloto from "../roteiros/piloto-flexao.json";
import { C, FPS } from "./tema";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Teste" component={Teste} width={1080} height={1920} fps={FPS} durationInFrames={360} />
    <Composition id="Desafio" component={Desafio} width={1080} height={1920} fps={FPS} durationInFrames={300}
      defaultProps={piloto as unknown as Roteiro} calculateMetadata={({ props }) => ({ durationInFrames: props.total ?? 300 })} />
    <Still id="Folha" component={Folha} width={1600} height={1500} />
    <Still id="Perfil" component={Perfil} width={1080} height={1080} />
    <Still id="Capa" component={Capa} width={1080} height={1920}
      defaultProps={{ selo: "DESAFIO 30 DIAS", linha1: "FLEXÃO", linha2: "DO ZERO", exercicio: "flexao" as const, musculos: ["triceps" as const, "peito" as const], fundo: C.petroleo }} />
  </>
);
