import { loadFont as loadLilita } from "@remotion/google-fonts/LilitaOne";
import { loadFont as loadNunito } from "@remotion/google-fonts/Nunito";

export const fonteTitulo = loadLilita().fontFamily;
export const fonteTexto = loadNunito("normal", { weights: ["800", "900"] }).fontFamily;

// Paleta "Treino na Sala"
export const C = {
  violeta: "#6A3DE8", violetaEscuro: "#43209E", coral: "#FF5A4F", coralEscuro: "#D93A35",
  lima: "#C9F23A", limaEscuro: "#93BC12", petroleo: "#1FA59A", petroleoEscuro: "#12756F",
  azul: "#2A86D9", creme: "#FFF1E3", parede: "#FFD9C2", paredeEscura: "#FFBFA3", piso: "#C98B62", pisoEscuro: "#A96E48",
  pele: "#C47A48", peleLuz: "#E09A66", peleSombra: "#96552D", cabelo: "#3A1D2B", cabeloLuz: "#5E3346",
  escuro: "#251640", branco: "#FFFFFF", certo: "#22B86A", errado: "#E8323C", brasa: "#FF7A00",
};
export const ARROBA = "@treinonasala_";
export const FPS = 30;
