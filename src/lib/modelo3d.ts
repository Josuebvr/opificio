/**
 * Mostra um modelo .glb que se gira e se aproxima com o mouse, com o dedo ou com o teclado.
 * Carregado só quando a obra aparece na tela (ver components/Giro360.astro).
 */
import {
  ACESFilmicToneMapping, Color, DirectionalLight, HemisphereLight, Material, Mesh, MeshBasicMaterial, MeshPhysicalMaterial,
  MeshStandardMaterial, MOUSE, PCFShadowMap, PerspectiveCamera, PlaneGeometry, PMREMGenerator, Scene, Spherical,
  TextureLoader, Vector3, WebGLRenderer,
} from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { MeshoptDecoder } from 'three/addons/libs/meshopt_decoder.module.js';

const GRAU = Math.PI / 180;

/**
 * Enquadramento de cada modelo, igual ao das imagens do giro, para a troca não dar salto.
 * Medidas em milímetros e ângulos em graus; o azimute é o do quadro 00.
 */
export type Vista = {
  alvoY: number;
  distancia: number;
  elevacao: number;
  azimute: number;
  /** Lado do quadrado da sombra no chão. */
  chao: number;
  perto: number;
  longe: number;
};

/** O Robô de Sumô, a primeira obra com 3D. */
export const VISTA_PADRAO: Vista = { alvoY: 37, distancia: 585, elevacao: 13, azimute: -35, chao: 430, perto: 260, longe: 700 };

/** PETG translúcido: linhas das camadas e, na carcaça, a retícula do preenchimento. */
function petg(carcaca: boolean) {
  const m = new MeshPhysicalMaterial({
    color: 0xcdd5da, roughness: 0.32, clearcoat: 0.5, clearcoatRoughness: 0.3,
    sheen: 0.4, sheenColor: new Color(0xeaf4ff), sheenRoughness: 0.6,
  });
  m.onBeforeCompile = (s) => {
    s.vertexShader = s.vertexShader
      .replace('#include <common>', '#include <common>\nvarying vec3 vP;')
      .replace('#include <begin_vertex>', '#include <begin_vertex>\nvP = (modelMatrix * vec4(position, 1.)).xyz;');
    s.fragmentShader = s.fragmentShader
      .replace('#include <common>', '#include <common>\nvarying vec3 vP;')
      .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
        { float a = vP.y * 5.712; float nitidez = clamp(1. - fwidth(a) * .35, 0., 1.);
          normal = normalize(normal + (viewMatrix * vec4(0., 1., 0., 0.)).xyz * sin(a) * .075 * nitidez); }`);
    if (carcaca) {
      s.fragmentShader = s.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
        { float l1 = abs(fract((vP.x + vP.z + vP.y) / 7.5) - .5), l2 = abs(fract((vP.z - vP.x - vP.y) / 7.5) - .5);
          diffuseColor.rgb *= 1. - .1 * min(smoothstep(.09, 0., l1) + smoothstep(.09, 0., l2), 1.2); }`);
    }
  };
  m.customProgramCacheKey = () => (carcaca ? 'petg-carcaca' : 'petg');
  return m;
}

const MATERIAIS: Record<string, () => Material> = {
  casco: () => petg(true),
  petg: () => petg(false),
  elo: () => new MeshPhysicalMaterial({ color: 0xc6cfd5, roughness: 0.36, clearcoat: 0.4, clearcoatRoughness: 0.3 }),
  borracha: () => new MeshStandardMaterial({ color: 0x17181a, roughness: 0.88 }),
  latao: () => new MeshStandardMaterial({ color: 0x9a8a66, metalness: 1, roughness: 0.38 }),
  escuro: () => new MeshStandardMaterial({ color: 0x15120d, roughness: 0.8 }),
  mola: () => new MeshStandardMaterial({ color: 0x4a4642, metalness: 0.9, roughness: 0.42 }),
  plastico: () => new MeshPhysicalMaterial({ color: 0x0c0c0d, roughness: 0.42, clearcoat: 0.2 }),
  branco: () => new MeshStandardMaterial({ color: 0xf2f2f2, roughness: 0.6 }),
  // Op. 0003: a caixinha em PLA branco, os botões em PLA rosa e o vidro do papel eletrônico
  caixa: () => new MeshPhysicalMaterial({ color: 0xf3f2ee, roughness: 0.72, sheen: 0.3, sheenColor: new Color(0xffffff), sheenRoughness: 0.8 }),
  rosa: () => new MeshPhysicalMaterial({ color: 0xf0a49b, roughness: 0.66, sheen: 0.3, sheenColor: new Color(0xffe4de) }),
  painel: () => new MeshPhysicalMaterial({ color: 0xd9d9d3, roughness: 0.32, clearcoat: 0.6, clearcoatRoughness: 0.2 }),
  placa: () => new MeshStandardMaterial({ color: 0x2a2b2d, roughness: 0.7 }),
};

export type Modelo3D = { aproximar(fator: number): void };

export async function montarModelo(
  palco: HTMLElement,
  modelo: string,
  sombra: string,
  aoTocar: () => void,
  vista: Vista = VISTA_PADRAO,
): Promise<Modelo3D> {
  const ALVO = new Vector3(0, vista.alvoY, 0);
  const DISTANCIA = vista.distancia;
  const POLAR = (90 - vista.elevacao) * GRAU;
  const AZIMUTE = vista.azimute * GRAU;
  const renderer = new WebGLRenderer({ antialias: true, alpha: true });
  const tela = renderer.domElement;
  try {
    const [gltf, texturaSombra] = await Promise.all([
      new GLTFLoader().setMeshoptDecoder(MeshoptDecoder).loadAsync(modelo),
      new TextureLoader().loadAsync(sombra),
    ]);

    const estreita = matchMedia('(max-width: 44rem)').matches;
    renderer.toneMapping = ACESFilmicToneMapping;
    renderer.toneMappingExposure = 0.8;
    renderer.shadowMap.enabled = true;
    renderer.shadowMap.type = PCFShadowMap;

    const cena = new Scene();
    const pmrem = new PMREMGenerator(renderer);
    cena.environment = pmrem.fromScene(new RoomEnvironment(), 0.03).texture;
    cena.environmentIntensity = 0.28;
    pmrem.dispose();

    // No robô, as malhas trazem só um lado da esteira e da suspensão; o outro é o reflexo dele.
    const lado = gltf.scene.getObjectByName('lado');
    if (lado) {
      const outro = lado.clone();
      outro.scale.z *= -1;
      lado.parent!.add(outro);
    }
    const prontos: Record<string, Material> = {};
    gltf.scene.traverse((o) => {
      if (!(o instanceof Mesh)) return;
      const nome = (o.material as Material).name;
      if (nome in MATERIAIS) prontos[nome] ??= MATERIAIS[nome]();
      o.material = prontos[nome] ?? o.material;
      o.castShadow = o.receiveShadow = true;
      // Imagem desenhada no modelo (a tela da Op. 0003): nítida também quando vista de lado.
      const { map } = o.material as MeshStandardMaterial;
      if (map) map.anisotropy = renderer.capabilities.getMaxAnisotropy();
    });
    cena.add(gltf.scene);

    const chao = new Mesh(
      new PlaneGeometry(vista.chao, vista.chao),
      new MeshBasicMaterial({ map: texturaSombra, transparent: true, depthWrite: false, toneMapped: false }),
    );
    chao.rotation.x = -Math.PI / 2;
    cena.add(chao);

    cena.add(new HemisphereLight(0xffffff, 0x8f8a84, 0.55));
    const luzes = [
      [-190, 330, 230, 1.7, 2048],
      [230, 300, 150, 0.8, 1024],
      [60, 340, -260, 1.0, 1024],
    ];
    for (const [i, [x, y, z, forca, mapa]] of luzes.entries()) {
      const luz = new DirectionalLight(0xffffff, forca);
      luz.position.set(x, y, z);
      cena.add(luz);
      if (estreita && i === 2) continue; // no celular, uma sombra a menos
      luz.castShadow = true;
      luz.shadow.mapSize.set(mapa, mapa);
      const c = luz.shadow.camera;
      c.left = c.bottom = -150;
      c.right = c.top = 150;
      c.near = 100;
      c.far = 800;
      luz.shadow.bias = -0.0008;
      luz.shadow.normalBias = 0.35;
      luz.shadow.radius = 3;
    }

    const camera = new PerspectiveCamera(19, 2, 60, 1600);
    // Na tela estreita o palco é mais alto que largo: um passo atrás, para o objeto caber ao girar.
    camera.position.setFromSpherical(new Spherical(DISTANCIA * (estreita ? 1.1 : 1), POLAR, AZIMUTE)).add(ALVO);

    const controles = new OrbitControls(camera, tela);
    controles.target.copy(ALVO);
    controles.enablePan = false;
    controles.enableDamping = true;
    controles.dampingFactor = 0.07;
    controles.rotateSpeed = 0.9;
    controles.minDistance = vista.perto;
    controles.maxDistance = vista.longe;
    controles.minPolarAngle = 12 * GRAU;
    controles.maxPolarAngle = 89 * GRAU;
    controles.mouseButtons = { LEFT: MOUSE.ROTATE, MIDDLE: null, RIGHT: null };
    // O dedo na vertical continua rolando a página; na horizontal, gira. Dois dedos aproximam.
    tela.style.touchAction = 'pan-y';
    // A roda do mouse rola a página; com Ctrl (ou a pinça do touchpad), aproxima.
    tela.addEventListener('wheel', (e) => { if (!e.ctrlKey) e.stopImmediatePropagation(); }, { capture: true });
    controles.update();

    // Desenha só quando algo muda, para não gastar bateria.
    let pedido = 0;
    const desenhar = () => {
      pedido = 0;
      controles.update();
      renderer.render(cena, camera);
    };
    const pedir = () => { pedido ||= requestAnimationFrame(desenhar); };
    controles.addEventListener('change', pedir);

    const medir = () => {
      const { clientWidth: l, clientHeight: a } = palco;
      if (!l || !a) return;
      renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
      renderer.setSize(l, a, false);
      camera.aspect = l / a;
      camera.updateProjectionMatrix();
      renderer.render(cena, camera);
    };
    // As luzes e o objeto não se mexem: as sombras são calculadas uma vez.
    await renderer.compileAsync(cena, camera);
    medir();
    renderer.shadowMap.autoUpdate = false;
    new ResizeObserver(medir).observe(palco);

    const orbitar = (dTheta: number, dPhi: number, fator = 1) => {
      const e = new Spherical().setFromVector3(camera.position.clone().sub(ALVO));
      e.theta += dTheta;
      e.phi = Math.min(Math.max(e.phi + dPhi, controles.minPolarAngle), controles.maxPolarAngle);
      e.radius = Math.min(Math.max(e.radius * fator, controles.minDistance), controles.maxDistance);
      camera.position.setFromSpherical(e).add(ALVO);
      pedir();
    };

    let tocado = false;
    const tocar = () => {
      tocado = true;
      aoTocar();
    };
    controles.addEventListener('start', tocar);
    palco.addEventListener('keydown', (e) => {
      const p = 10 * GRAU;
      const gesto: Record<string, () => void> = {
        ArrowLeft: () => orbitar(p, 0),
        ArrowRight: () => orbitar(-p, 0),
        ArrowUp: () => orbitar(0, p),
        ArrowDown: () => orbitar(0, -p),
        '+': () => orbitar(0, 0, 0.85),
        '=': () => orbitar(0, 0, 0.85),
        '-': () => orbitar(0, 0, 1.18),
      };
      if (!gesto[e.key] || e.ctrlKey || e.metaKey) return;
      e.preventDefault();
      tocar();
      gesto[e.key]();
    });

    palco.append(tela);

    // Uma volta lenta, uma vez só, para mostrar que o objeto gira.
    if (!matchMedia('(prefers-reduced-motion: reduce)').matches) {
      const inicio = performance.now();
      let feito = 0;
      const volta = (agora: number) => {
        if (tocado) return;
        const t = Math.min(Math.max((agora - inicio) / 5000, 0), 1);
        const suave = t < 0.5 ? 2 * t * t : 1 - (2 - 2 * t) ** 2 / 2;
        orbitar((suave - feito) * 2 * Math.PI, 0);
        feito = suave;
        if (t < 1) requestAnimationFrame(volta);
      };
      requestAnimationFrame(volta);
    }

    return {
      aproximar(fator) {
        tocar();
        orbitar(0, 0, fator);
      },
    };
  } catch (erro) {
    renderer.dispose();
    throw erro;
  }
}
