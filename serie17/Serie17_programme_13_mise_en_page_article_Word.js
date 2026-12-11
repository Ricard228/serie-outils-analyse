// Article scientifique – version 2 (Book Antiqua, analyses de robustesse, cartes SIG, réseaux de neurones).
// Exécution : node construire_article_v2.js  (NODE_PATH = dossier npm global contenant "docx")
const fs = require("fs");
const path = require("path");
const {
  Document, Packer, Paragraph, TextRun, ImageRun, Table, TableRow, TableCell, AlignmentType, WidthType, BorderStyle,
  ShadingType, HeadingLevel, PageBreak, Header, Footer, PageNumber, TabStopType, Tab, FootnoteReferenceRun, VerticalAlign,
  Math: OMath, MathRun, MathFraction, MathSum, MathSuperScript, MathSubScript, MathRoundBrackets, MathRadical,
  SectionType, PageOrientation, ExternalHyperlink,
} = require("docx");

const ICI = __dirname;
const FIG = path.join(ICI, "..", "figures");
const CAR = path.join(ICI, "cartes");
const AN = path.join(ICI, "analyses");
const lire = (f) => JSON.parse(fs.readFileSync(f, "utf8"));
const R = lire(path.join(ICI, "resultats_article.json"));
const RB = lire(path.join(AN, "resultats_robustesse.json"));
const MA = lire(path.join(AN, "resultats_ml_avance.json"));
const DL = lire(path.join(AN, "resultats_dl_avance.json"));
const SY = lire(path.join(AN, "resultats_synthese.json"));
const PREF = fs.readFileSync(path.join(AN, "pauvrete_prefectures.csv"), "utf8").trim().split(/\r?\n/).slice(1)
  .map((l) => { const [u, p, n] = l.split(","); return { unite: u, p0: +p, n: +n }; });

// ------------------------------------------------------------------ utilitaires
const W = 9072, FONT = "Book Antiqua";
const fr = (x, d = 1) => (x === null || x === undefined || Number.isNaN(+x)) ? "–"
  : Number(x).toLocaleString("fr-FR", { minimumFractionDigits: d, maximumFractionDigits: d });
const en = (x, d = 1) => Number(x).toLocaleString("en-US", { minimumFractionDigits: d, maximumFractionDigits: d });
const pct = (x, d = 1) => fr(100 * x, d);
const ent = (x) => Math.round(x).toLocaleString("fr-FR");
const entEn = (x) => Math.round(x).toLocaleString("en-US");
const et = (p) => (p < 0.01 ? "***" : p < 0.05 ? "**" : p < 0.1 ? "*" : "");
const get = (arr, k, v) => { const r = arr.find((x) => x[k] === v); if (!r) throw new Error(`introuvable : ${k}=${v}`); return r; };

function runs(segs, base = {}) {
  return (Array.isArray(segs) ? segs : [segs]).map((s) => {
    if (typeof s === "string") return new TextRun({ text: s, font: FONT, ...base });
    if (s.fn) return new FootnoteReferenceRun(s.fn);
    return new TextRun({ text: s.t, bold: s.b, italics: s.i, superScript: s.sup, subScript: s.sub, font: FONT, ...base });
  });
}
const P = (segs, opt = {}) => new Paragraph({ alignment: AlignmentType.JUSTIFIED, ...opt, children: runs(segs, opt.run || {}) });
const H = (lvl) => (t) => new Paragraph({ heading: lvl, children: [new TextRun({ text: t, font: FONT })] });
const H1 = H(HeadingLevel.HEADING_1), H2 = H(HeadingLevel.HEADING_2), H3 = H(HeadingLevel.HEADING_3);
const saut = () => new Paragraph({ children: [new PageBreak()] });

// --- Numérotation contrôlée des tableaux et figures (ordre fixé à l'avance)
const ORDRE_T = ["base", "vars", "desc", "fgt", "educ", "gini", "acces", "logit", "specs", "valid", "shap", "robuste", "loro",
  "ciblage", "cibreg", "km", "grille", "final", "limites", "hp", "pref", "plis"];
const ORDRE_F = ["admin", "smlp", "sftt", "pyr", "p0ic", "dist", "cp0", "cp1", "cp2", "lorenz", "cgini", "heat", "corr", "cconso",
  "celec", "cpref", "ame", "valid", "rocpr", "shap", "shapdep", "courbcib", "cexcl", "acp", "dlgrille", "attention", "compic"];
const T = (k) => { const i = ORDRE_T.indexOf(k); if (i < 0) throw new Error("tableau inconnu " + k); return `tableau ${i + 1}`; };
const F = (k) => { const i = ORDRE_F.indexOf(k); if (i < 0) throw new Error("figure inconnue " + k); return `figure ${i + 1}`; };
let iT = 0, iF = 0;
function legende(type, cle, titre) {
  const ordre = type === "Tableau" ? ORDRE_T : ORDRE_F, i = type === "Tableau" ? iT++ : iF++;
  if (ordre[i] !== cle) throw new Error(`${type} hors ordre : attendu ${ordre[i]}, reçu ${cle}`);
  const cap = new Paragraph({ alignment: AlignmentType.CENTER, keepNext: type === "Tableau",
    spacing: { before: type === "Tableau" ? 160 : 60, after: type === "Tableau" ? 80 : 40 },
    children: [new TextRun({ text: `${type} ${i + 1} – `, bold: true, size: 20, font: FONT }), new TextRun({ text: titre, size: 20, font: FONT })] });
  return type === "Tableau" ? [introduction("T", cle), cap] : cap;
}
// Phrase d'introduction placée juste avant chaque tableau, figure ou carte (obligatoire)
function introduction(type, cle) {
  const f = (type === "T" ? INTRO_T : INTRO_F)[cle];
  if (!f) throw new Error(`Introduction manquante pour ${type}:${cle}`);
  return new Paragraph({ alignment: AlignmentType.JUSTIFIED, keepNext: true, spacing: { before: 120, after: 100 }, children: runs(f()) });
}
const source = (t) => new Paragraph({ spacing: { before: 40, after: 200 }, children: [new TextRun({ text: t, italics: true, size: 16, font: FONT })] });

function figure(fichier, cle, titre, largeurPx = 560, note = "Source : EHCVM 2021-2022 (Togo), calculs de l'auteur.", dossier = FIG) {
  const buf = fs.readFileSync(path.join(dossier, fichier));
  const wpx = buf.readUInt32BE(16), hpx = buf.readUInt32BE(20), h = Math.round(largeurPx * hpx / wpx);
  return [introduction("F", cle), new Paragraph({ alignment: AlignmentType.CENTER, keepNext: true, spacing: { before: 80, after: 0 },
      children: [new ImageRun({ type: "png", data: buf, transformation: { width: largeurPx, height: h }, altText: { title: titre, description: titre, name: fichier } })] }),
    legende("Figure", cle, titre), source(note)];
}
// Les cartes (planches A4 paysage) sont placées chacune sur une page en orientation paysage
// « avant » : éléments (titre, paragraphe) placés sur la même page paysage, au-dessus de la carte
const carte = (f, cle, titre, note, avant = [], largeur = 730) => [{ __paysage: [...avant, ...figure(f, cle, titre, largeur, note || "Sources : INSEED, EHCVM 2021-2022 ; fond de carte RGPH4 (2010) ; calculs et cartographie de l'auteur.", CAR)] }];

const AUCUN = { style: BorderStyle.NONE, size: 0, color: "FFFFFF" };
function tableau(entetes, lignes, largeurs, opt = {}) {
  const total = largeurs.reduce((a, b) => a + b, 0), taille = opt.taille || 17;
  const cell = (txt, j, i, entete) => {
    const der = i === lignes.length - 1, gras = entete || (opt.gras && opt.gras(i));
    const fond = opt.fond && !entete && opt.fond(i) ? { type: ShadingType.CLEAR, color: "auto", fill: "EEF2F7" } : undefined;
    return new TableCell({ width: { size: largeurs[j], type: WidthType.DXA }, verticalAlign: VerticalAlign.CENTER, shading: fond,
      margins: { top: 35, bottom: 35, left: 60, right: 60 },
      borders: { top: entete ? { style: BorderStyle.SINGLE, size: 12, color: "000000" } : AUCUN,
        bottom: entete ? { style: BorderStyle.SINGLE, size: 6, color: "000000" } : der ? { style: BorderStyle.SINGLE, size: 12, color: "000000" } : AUCUN,
        left: AUCUN, right: AUCUN },
      children: [new Paragraph({ keepNext: !der && !opt.coupable, spacing: { before: 0, after: 0, line: 252 }, alignment: (j === 0 || (opt.gauche || []).includes(j)) ? AlignmentType.LEFT : AlignmentType.CENTER,
        children: [new TextRun({ text: String(txt), bold: gras, size: taille, font: FONT, italics: !!(opt.italique && i >= 0 && opt.italique(i, j)) })] })] });
  };
  return new Table({ width: { size: total, type: WidthType.DXA }, columnWidths: largeurs, alignment: AlignmentType.CENTER,
    borders: { top: AUCUN, bottom: AUCUN, left: AUCUN, right: AUCUN, insideHorizontal: AUCUN, insideVertical: AUCUN },
    rows: [new TableRow({ tableHeader: true, cantSplit: true, children: entetes.map((t, j) => cell(t, j, -1, true)) }),
      ...lignes.map((l, i) => new TableRow({ cantSplit: true, children: l.map((t, j) => cell(t, j, i, false)) }))] });
}

let nE = 0;
function equation(enfants) {
  nE += 1;
  return new Paragraph({ tabStops: [{ type: TabStopType.CENTER, position: W / 2 }, { type: TabStopType.RIGHT, position: W }], spacing: { before: 120, after: 120 },
    children: [new TextRun({ children: [new Tab()] }), new OMath({ children: enfants }), new TextRun({ font: FONT, children: [new Tab(), `(${nE})`] })] });
}
const m = (t) => new MathRun(t);
const frac = (n, d) => new MathFraction({ numerator: n, denominator: d });
const sub = (c, s) => new MathSubScript({ children: c, subScript: s });
const sup = (c, s) => new MathSuperScript({ children: c, superScript: s });
const somme = (c, s, p) => new MathSum({ children: c, subScript: s, superScript: p });
const par = (c) => new MathRoundBrackets({ children: c });

// ------------------------------------------------------------------ valeurs clés
const E = R.echantillon, D0 = R.demo, LS = R.logit_stats;
const IC = (g) => get(RB.fgt_ic, "groupe", g);
const tg = IC("Togo"), ru = IC("Rural"), ur = IC("Urbain"), sav = IC("Savanes"), gl = IC("Grand Lomé"), kara = IC("Kara");
const FG = (g) => get(R.fgt, "groupe", g);
const lg = (v) => get(R.logit, "var", v);
const V = (mo) => get(MA.validation, "modele", mo);
const C = (mo) => get(SY.comparaison, "modele", mo);
const lgbm = C("LightGBM"), logit = C("Régression logistique"), pmt = C("PMT classique (MCO)"), xgb = C("XGBoost");
const mlp = C("MLP + plongements"), ftt = C("FT-Transformer"), ens3 = C("Ensemble (LightGBM + MLP + FT-T.)"), ens2 = C("Ensemble (LightGBM + XGBoost)");
const dif = SY.diff_lgbm_logit;
const rob = (mo) => get(MA.pmt_robuste, "modele", mo);
const cibR = (r) => get(MA.ciblage_region, "region", r);
const loroMin = MA.loro.reduce((a, b) => (a.auc_lgbm < b.auc_lgbm ? a : b)), loroMax = MA.loro.reduce((a, b) => (a.auc_lgbm > b.auc_lgbm ? a : b));
const gT = get(R.inegalites, "groupe", "Togo"), sh = R.shap, ed = (g) => get(R.fgt_educ, "groupe", g);
const km0 = R.kmeans.find((k) => k.pauv < 0.3), km1 = R.kmeans.find((k) => k.pauv >= 0.3);
const MB = DL.mlp_best, FT = DL.ftt;
const robL = rob("LightGBM");
const exclLG = lgbm.exclusion, exclPMT = pmt.exclusion;
const specP = (v, col) => { const r = RB.specs.find((x) => x.var === v); return r ? r[col] : NaN; };

// ------------------------------------------------------------------ phrases d'introduction (avant chaque élément)
const INTRO_T = {
  base: () => `Le ${T("base")} présente la structure de cette base : pour chaque table, sa clé primaire, ses clés étrangères, son nombre de lignes et son contenu.`,
  vars: () => `Ces variables sont regroupées en sept blocs thématiques, détaillés dans le ${T("vars")} ; les variables jugées manipulables y sont signalées par un astérisque.`,
  desc: () => `Le ${T("desc")} compare les moyennes pondérées des principales caractéristiques des ménages pauvres et non pauvres, avec la p-valeur du test d'égalité des moyennes.`,
  fgt: () => `Le ${T("fgt")} rassemble les trois indices FGT par milieu et par région, avec les intervalles de confiance à 95 %, les effets de plan et les erreurs-types.`,
  educ: () => `Le ${T("educ")} décline l'incidence et la profondeur de la pauvreté selon le niveau d'instruction et le sexe du chef de ménage.`,
  gini: () => `Le ${T("gini")} présente l'indice de Gini et son intervalle de confiance, ainsi que la part de la consommation détenue par les 20 % les plus pauvres (Q1) et par les 20 % les plus aisés (Q5).`,
  acces: () => `Le ${T("acces")} détaille, région par région, la part de la population ayant accès aux principaux services et possédant les principaux actifs.`,
  logit: () => `Le ${T("logit")} présente les coefficients, les erreurs-types groupées, les rapports de chances et les effets marginaux moyens du modèle logit de référence.`,
  specs: () => `Le ${T("specs")} reporte côte à côte les effets marginaux moyens des six spécifications, afin d'apprécier la stabilité des signes, des ordres de grandeur et de la significativité.`,
  valid: () => `Le ${T("valid")} confronte, pour chaque méthode, l'AUC obtenue en validation aléatoire et en validation par grappes, ainsi que l'AUC pondérée, la précision moyenne et le score de Brier.`,
  shap: () => `Le ${T("shap")} classe les quinze variables les plus influentes selon la valeur absolue moyenne de leurs contributions SHAP.`,
  robuste: () => `Le ${T("robuste")} compare l'AUC du PMT complet et celle du PMT robuste, pour la régression logistique et pour LightGBM.`,
  loro: () => `Le ${T("loro")} reporte, pour chaque région prédite à partir des cinq autres, l'AUC des deux modèles ainsi que les taux de pauvreté observé et prédit.`,
  ciblage: () => `Le ${T("ciblage")} présente les erreurs d'exclusion et d'inclusion pondérées de chaque modèle lorsque la couverture est fixée au taux de pauvreté.`,
  cibreg: () => `Le ${T("cibreg")} décompose ces résultats par région : taux de pauvreté observé, part de la population ciblée et erreur d'exclusion.`,
  km: () => `Le ${T("km")} décrit les deux profils issus de la classification selon leurs principales caractéristiques.`,
  grille: () => `Le ${T("grille")} reporte l'AUC moyenne, sa dispersion entre plis et la durée d'entraînement de chacune des six configurations du MLP.`,
  final: () => `Le ${T("final")} synthétise la comparaison des neuf approches : AUC, intervalle de confiance, AUC pondérée et erreurs de ciblage à couverture fixe.`,
  limites: () => `Le ${T("limites")} présente, pour chacun de ces enjeux, le traitement appliqué et le résultat obtenu.`,
  hp: () => `Le ${T("hp")} détaille les hyperparamètres retenus pour chacun des sept modèles.`,
  pref: () => `Le ${T("pref")} reporte l'incidence estimée de la pauvreté et le nombre de ménages enquêtés pour chacune des 36 unités préfectorales, classées par incidence décroissante.`,
  plis: () => `Le ${T("plis")} détaille, pour chaque pli de la validation par grappes, l'AUC, le nombre d'époques avant l'arrêt précoce et la durée d'entraînement des deux réseaux.`,
};
const INTRO_F = {
  admin: () => `La carte administrative de la ${F("admin")} présente ce découpage : les six régions statistiques, les limites des préfectures, la capitale et les chefs-lieux de région.`,
  smlp: () => `La ${F("smlp")} schématise cette architecture, des variables d'entrée et de leurs plongements jusqu'à la probabilité de pauvreté en sortie.`,
  sftt: () => `La ${F("sftt")} représente l'enchaînement de la tokenisation des variables, des deux blocs d'encodeur et de la tête de classification.`,
  pyr: () => `La pyramide des âges de la ${F("pyr")} illustre cette structure démographique.`,
  cp0: () => `La carte de la ${F("cp0")} représente l'incidence de la pauvreté dans chaque région, avec son intervalle de confiance à 95 % entre crochets.`,
  p0ic: () => `La ${F("p0ic")} visualise ces intervalles de confiance et les situe par rapport à la moyenne nationale.`,
  cp1: () => `La carte de la ${F("cp1")} représente la profondeur de la pauvreté, c'est-à-dire l'écart moyen des pauvres au seuil, exprimé en pourcentage du seuil.`,
  cp2: () => `La carte de la ${F("cp2")} représente la sévérité de la pauvreté, indice qui accorde davantage de poids aux plus pauvres.`,
  dist: () => `La ${F("dist")} montre la distribution du logarithme de la consommation par tête selon le milieu de résidence, ainsi que sa dispersion par région.`,
  lorenz: () => `Les courbes de Lorenz de la ${F("lorenz")} représentent la part cumulée de la consommation détenue par chaque part cumulée de la population.`,
  cgini: () => `La carte de la ${F("cgini")} représente l'indice de Gini de chaque région.`,
  cconso: () => `La carte de la ${F("cconso")} représente la consommation annuelle moyenne par tête de chaque région, en milliers de FCFA.`,
  heat: () => `La carte de chaleur de la ${F("heat")} résume visuellement les taux d'accès présentés dans le tableau précédent.`,
  celec: () => `La carte de la ${F("celec")} représente l'accès à l'électricité du réseau dans chaque région.`,
  corr: () => `La matrice de la ${F("corr")} présente les corrélations entre le niveau de vie et les principales caractéristiques des ménages.`,
  cpref: () => `La carte de la ${F("cpref")} représente l'incidence estimée de la pauvreté dans chaque préfecture ; les unités de moins de 60 ménages enquêtés sont hachurées.`,
  ame: () => `La ${F("ame")} représente les effets marginaux moyens et leurs intervalles de confiance à 95 %, classés par ordre de grandeur.`,
  valid: () => `La ${F("valid")} illustre, pour chaque modèle, l'écart entre les deux schémas de validation.`,
  rocpr: () => `La ${F("rocpr")} réunit les courbes ROC, les courbes précision-rappel et les diagrammes de fiabilité des quatre principaux modèles.`,
  shap: () => `La ${F("shap")} représente la distribution des valeurs SHAP de chaque ménage pour ces quinze variables, la couleur indiquant la valeur prise par la variable.`,
  shapdep: () => `La ${F("shapdep")} représente la valeur SHAP de chaque ménage en fonction de la valeur de quatre variables clés.`,
  courbcib: () => `La ${F("courbcib")} représente l'erreur d'exclusion de quatre modèles en fonction de la part de la population ciblée.`,
  cexcl: () => `La carte de la ${F("cexcl")} représente l'erreur d'exclusion de chaque région lorsque la règle de ciblage nationale est appliquée uniformément.`,
  acp: () => `La ${F("acp")} projette les ménages sur les deux premiers axes de l'analyse en composantes principales, colorés selon leur groupe.`,
  dlgrille: () => `La ${F("dlgrille")} représente les courbes d'apprentissage des deux réseaux sur le premier pli et la grille d'hyperparamètres du MLP.`,
  attention: () => `La ${F("attention")} représente les quinze variables qui reçoivent la plus forte attention du jeton [CLS].`,
  compic: () => `La ${F("compic")} représente l'AUC de chaque approche avec son intervalle de confiance à 95 %, la couleur indiquant la famille de méthodes.`,
};

// ------------------------------------------------------------------ contenu
const TITRE = "Pauvreté monétaire, inégalités et ciblage des ménages au Togo : économétrie, apprentissage automatique, apprentissage profond et cartographie à partir de l'EHCVM 2021-2022";
const TITLE_EN = "Monetary poverty, inequality and household targeting in Togo: econometrics, machine learning, deep learning and mapping using the 2021-2022 EHCVM";
const C_ = [];

// ---- Page de garde : titre, auteur, contact, date et encadré « Reproductibilité »
const ligneRepro = (titre, texte) => new Paragraph({ alignment: AlignmentType.JUSTIFIED, spacing: { after: 70, line: 264 },
  children: [new TextRun({ text: titre + " : ", bold: true, size: 18, font: FONT, color: "1F3864" }), new TextRun({ text: texte, size: 18, font: FONT })] });
const NAVYB = { style: BorderStyle.SINGLE, size: 12, color: "1F3864" };
const encadreRepro = new Table({
  width: { size: W, type: WidthType.DXA }, columnWidths: [W], alignment: AlignmentType.CENTER,
  rows: [new TableRow({ children: [new TableCell({
    width: { size: W, type: WidthType.DXA }, shading: { type: ShadingType.CLEAR, color: "auto", fill: "EEF2F7" },
    margins: { top: 140, bottom: 120, left: 220, right: 220 },
    borders: { top: NAVYB, bottom: NAVYB, left: NAVYB, right: NAVYB },
    children: [
      new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 120 }, children: [new TextRun({ text: "REPRODUCTIBILITÉ", bold: true, size: 22, font: FONT, color: "1F3864" })] }),
      ligneRepro("Données", "Enquête harmonisée sur les conditions de vie des ménages (EHCVM) 2021-2022, Togo (INSEED) : 6 462 ménages, 28 815 individus, 540 grappes. Les fichiers Stata d'origine ne sont jamais modifiés ; ils sont intégrés dans une base SQLite relationnelle de six tables liées par des clés primaires et étrangères."),
      ligneRepro("Code", "Notebooks Jupyter 01 à 05 (base de données, statistiques, apprentissage automatique, apprentissage profond, pilotage) et scripts Python d'analyse : robustesse, apprentissage automatique avancé, apprentissage profond avancé, synthèse, cartographie et schémas des réseaux."),
      ligneRepro("Environnement", "Python 3.12 ; pandas, SQLAlchemy, statsmodels, scikit-learn, XGBoost, LightGBM, SHAP, PyTorch 2.15 (processeur), GeoPandas ; mise en page générée automatiquement à partir des résultats sauvegardés."),
      ligneRepro("Protocole", "Graine aléatoire fixée à 42 ; cinq plis de validation croisée construits par grappes, identiques pour tous les modèles ; intervalles de confiance par linéarisation (strates × grappes) et par bootstrap des grappes."),
      ligneRepro("Cartographie", "Fond des 37 préfectures du RGPH4 (2010), WGS 84 reprojeté en UTM zone 31 Nord (EPSG:32631) ; Grand Lomé = commune de Lomé et préfecture du Golfe."),
      ligneRepro("Régénération", "Exécuter dans l'ordre les scripts robustesse, ml_avance, dl_avance, synthese et cartes, puis le script de mise en page ; tous les chiffres du texte sont lus directement dans les fichiers de résultats."),
    ] })] })],
});
C_.push(
  new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 1200, after: 480 }, children: [new TextRun({ text: TITRE, bold: true, size: 34, font: FONT, color: "1F3864" })] }),
  new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 60 }, children: [new TextRun({ text: "Kossi Nevame AGBENU", bold: true, size: 26, font: FONT })] }),
  new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 60 }, children: [new TextRun({ text: "agbeknekoss@gmail.com", italics: true, size: 22, font: FONT })] }),
  new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 1100 }, children: [new TextRun({ text: "Décembre 2026", size: 22, font: FONT })] }),
  encadreRepro,
  saut(),
);

// ---- Résumé et abstract strictement parallèles (mêmes phrases, mêmes chiffres)
const dAUC = 100 * (robL.auc_complet - robL.auc_robuste);
const RES = [
  [`À partir de l'Enquête harmonisée sur les conditions de vie des ménages (EHCVM) 2021-2022 du Togo (${ent(E.menages)} ménages, ${E.grappes} grappes), cet article mesure la pauvreté monétaire et les inégalités et évalue la capacité de différentes méthodes à identifier les ménages pauvres sans observer leur consommation.`,
   `Using Togo's 2021-2022 Harmonized Survey on Household Living Conditions (EHCVM; ${entEn(E.menages)} households, ${E.grappes} clusters), this paper measures monetary poverty and inequality and assesses the ability of alternative methods to identify poor households without observing their consumption.`],
  [`Compte tenu du plan de sondage, l'incidence de la pauvreté atteint ${fr(tg.p0)} % (IC à 95 % : ${fr(tg.p0_lo)}–${fr(tg.p0_hi)} %) : ${fr(ru.p0)} % en milieu rural contre ${fr(ur.p0)} % en milieu urbain, de ${fr(gl.p0)} % dans le Grand Lomé à ${fr(sav.p0)} % dans les Savanes ; l'indice de Gini vaut ${fr(tg.gini, 3)}.`,
   `Accounting for the survey design, the poverty headcount is ${en(tg.p0)}% (95% CI: ${en(tg.p0_lo)}–${en(tg.p0_hi)}%): ${en(ru.p0)}% in rural areas versus ${en(ur.p0)}% in urban areas, from ${en(gl.p0)}% in Greater Lomé to ${en(sav.p0)}% in Savanes; the Gini index is ${en(tg.gini, 3)}.`],
  [`Une cartographie SIG régionale et préfectorale spatialise ces résultats.`,
   `Regional and prefecture-level GIS mapping spatializes these results.`],
  [`Des modèles logit, probit et linéaires pondérés, à erreurs-types groupées, identifient l'éducation du chef de ménage, la taille et la charge démographique du ménage ainsi que l'accès à l'électricité, à l'assainissement et au téléphone comme principaux corrélats de la pauvreté.`,
   `Weighted logit, probit and linear models with clustered standard errors identify the education of the household head, household size and dependency burden, and access to electricity, sanitation and phones as the main correlates of poverty.`],
  [`Sept méthodes de ciblage, de la régression linéaire au FT-Transformer, sont comparées par validation croisée par grappes.`,
   `Seven targeting methods, from linear regression to an FT-Transformer, are compared through cluster-based cross-validation.`],
  [`LightGBM obtient la meilleure AUC parmi les modèles individuels (${fr(lgbm.auc, 3)}), avec un faible avantage sur la régression logistique (+${fr(dif.moy, 3)} ; IC : ${fr(dif.lo, 3)}–${fr(dif.hi, 3)}) ; les réseaux profonds atteignent ${fr(mlp.auc, 3)} et ${fr(ftt.auc, 3)}, et leur combinaison avec LightGBM ${fr(ens3.auc, 3)}.`,
   `LightGBM achieves the highest AUC among individual models (${en(lgbm.auc, 3)}), with a small advantage over logistic regression (+${en(dif.moy, 3)}; CI: ${en(dif.lo, 3)}–${en(dif.hi, 3)}); deep networks reach ${en(mlp.auc, 3)} and ${en(ftt.auc, 3)}, and their combination with LightGBM ${en(ens3.auc, 3)}.`],
  [`À couverture égale au taux de pauvreté, ${fr(exclLG)} % des pauvres restent exclus avec LightGBM, contre ${fr(exclPMT)} % avec le PMT linéaire ; écarter les variables manipulables coûte ${fr(dAUC, 1)} point d'AUC.`,
   `At a coverage equal to the poverty rate, ${en(exclLG)}% of the poor remain excluded with LightGBM, versus ${en(exclPMT)}% with the linear PMT; discarding manipulable variables costs ${en(dAUC, 1)} AUC points.`],
  [`La qualité de l'information mobilisée compte donc davantage que la sophistication des algorithmes pour améliorer le ciblage des filets sociaux.`,
   `The quality of the information used therefore matters more than algorithmic sophistication for improving the targeting of social safety nets.`],
];
const RS = { size: 20 }, RSP = { after: 80, line: 252 };
const titreRes = (t) => new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 0, after: 100 }, border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: "1F3864", space: 3 } },
  children: [new TextRun({ text: t, bold: true, size: 24, font: FONT, color: "1F3864" })] });
C_.push(titreRes("Résumé"),
  P(RES.map((r) => r[0] + " "), { run: RS, spacing: RSP }),
  P([{ t: "Mots-clés : ", b: true }, "pauvreté monétaire ; plan de sondage ; ciblage ; Proxy Means Test ; validation croisée par grappes ; apprentissage automatique ; apprentissage profond ; SIG ; Togo."], { run: RS, spacing: RSP }),
  P([{ t: "Classification JEL : ", b: true }, "I32, C25, C45, C53, C83, O15, O55."], { run: RS, spacing: { after: 280, line: 252 } }),
  titreRes("Abstract"),
  new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 80, line: 252 }, children: [new TextRun({ text: TITLE_EN, italics: true, size: 20, font: FONT })] }),
  P(RES.map((r) => r[1] + " "), { run: RS, spacing: RSP }),
  P([{ t: "Keywords: ", b: true }, "monetary poverty; survey design; targeting; proxy means test; cluster-based cross-validation; machine learning; deep learning; GIS; Togo."], { run: RS, spacing: RSP }),
  P([{ t: "JEL classification: ", b: true }, "I32, C25, C45, C53, C83, O15, O55."], { run: RS, spacing: RSP }),
);

// ---- 1. Introduction
C_.push(H1("1. Introduction"),
  P(`La réduction de la pauvreté demeure l'objectif central des politiques de développement en Afrique subsaharienne. Au Togo, comme dans les autres États membres de l'UEMOA, l'Enquête harmonisée sur les conditions de vie des ménages (EHCVM) fournit une mesure de la pauvreté monétaire comparable entre pays. Son édition 2021-2022 permet de dresser un diagnostic actualisé de la pauvreté et des inégalités, dans un contexte marqué par les effets de la pandémie de Covid-19, la hausse des prix alimentaires et les tensions sécuritaires dans le nord du pays.`),
  P(`La question du ciblage des programmes sociaux est devenue décisive. Les transferts monétaires et les filets sociaux doivent atteindre les ménages pauvres alors que leur consommation, coûteuse à mesurer, n'est généralement pas observée hors des enquêtes. Le « Proxy Means Test » (PMT) répond à cette contrainte en prédisant le niveau de vie à partir de caractéristiques observables (Grosh et Baker, 1995 ; Coady, Grosh et Hoddinott, 2004), au prix d'erreurs d'inclusion et d'exclusion importantes (Brown, Ravallion et van de Walle, 2018). L'apprentissage automatique a renouvelé ces approches (McBride et Nichols, 2018 ; Aiken et al., 2022), tandis que l'apprentissage profond, dominant pour l'image et le texte, reste discuté sur données tabulaires (Gorishniy et al., 2021 ; Grinsztajn, Oyallon et Varoquaux, 2022).`),
  P(`L'étude se distingue par plusieurs choix méthodologiques qui en renforcent la fiabilité : une inférence qui respecte le plan de sondage (strates et grappes), une validation des modèles construite par grappes pour éviter toute fuite d'information entre ménages voisins, des indicateurs de performance et de ciblage pondérés, un PMT « robuste » excluant les variables manipulables, une évaluation de la transférabilité géographique et de la calibration, une recherche d'hyperparamètres en validation croisée pour les réseaux de neurones et une cartographie SIG de l'ensemble des résultats.`),
  P(`L'article apporte quatre contributions. (i) Il fournit un diagnostic de la pauvreté et des inégalités assorti d'intervalles de confiance tenant compte des strates et des grappes, et le spatialise par une cartographie SIG régionale et préfectorale. (ii) Il identifie les déterminants de la pauvreté et éprouve leur robustesse à six spécifications. (iii) Il compare sept méthodes de prédiction sur des plis de validation identiques, construits par grappes, et évalue leur transférabilité géographique, leur calibration et leurs erreurs de ciblage à couverture fixe. (iv) Il documente l'architecture, l'entraînement et l'interprétation (poids d'attention) de deux réseaux de neurones modernes.`),
  P(`La section 2 présente la littérature, la section 3 les données et la méthodologie, la section 4 les résultats, la section 5 la discussion et la section 6 conclut.`),
);

// ---- 2. Littérature
C_.push(H1("2. Revue de littérature"),
  H2("2.1. Mesure de la pauvreté et inférence sur données d'enquête"),
  P(`La famille d'indices de Foster, Greer et Thorbecke (1984) mesure l'incidence (P0), la profondeur (P1) et la sévérité (P2) de la pauvreté ; elle est décomposable par sous-groupes. Les inégalités sont résumées par l'indice de Gini et la courbe de Lorenz. Les enquêtes auprès des ménages reposant sur des plans de sondage stratifiés à plusieurs degrés, la précision des estimateurs doit tenir compte de la stratification et de la corrélation intra-grappe (Kish, 1965 ; Deaton, 1997) ; la linéarisation de Taylor et le rééchantillonnage des unités primaires sont les deux méthodes de référence (Wolter, 2007).`),
  H2("2.2. Ciblage par Proxy Means Test"),
  P(`Le PMT estime, sur une enquête de référence, une régression de la consommation sur des variables observables, puis applique les coefficients aux ménages candidats (Grosh et Baker, 1995). Coady, Grosh et Hoddinott (2004) montrent que ce ciblage est en moyenne progressif mais hétérogène ; Brown, Ravallion et van de Walle (2018), sur neuf pays africains, soulignent les erreurs d'exclusion élevées parmi les plus pauvres et l'arbitrage entre inclusion et exclusion.`),
  H2("2.3. Apprentissage automatique, validation et données structurées"),
  P(`Les forêts aléatoires (Breiman, 2001) et le gradient boosting (Chen et Guestrin, 2016 ; Ke et al., 2017) améliorent la prédiction hors échantillon du bien-être (McBride et Nichols, 2018). Les données alternatives (téléphonie, imagerie satellitaire) ont permis de cartographier la pauvreté (Blumenstock, Cadamuro et On, 2015 ; Jean et al., 2016) et, au Togo, de cibler le programme Novissi (Aiken et al., 2022). Lorsque les observations sont regroupées (spatialement ou hiérarchiquement), une validation croisée aléatoire surestime les performances : les blocs ou les groupes doivent être séparés entre apprentissage et test (Roberts et al., 2017). Les valeurs SHAP permettent d'interpréter les prédictions (Lundberg et Lee, 2017).`),
  H2("2.4. Apprentissage profond sur données tabulaires"),
  P(`Les plongements d'entités représentent chaque modalité d'une variable catégorielle par un vecteur appris (Guo et Berkhahn, 2016). Le FT-Transformer (Gorishniy et al., 2021) applique l'auto-attention (Vaswani et al., 2017) à des « jetons » de variables. Grinsztajn, Oyallon et Varoquaux (2022) montrent que, sur des données tabulaires de taille moyenne, les modèles d'arbres restent généralement supérieurs. Peu de travaux confrontent ces architectures aux enquêtes ménages africaines avec un protocole de validation adapté à leur structure en grappes.`),
);

// ---- 3. Données et méthodologie
C_.push(H1("3. Données et méthodologie"),
  H2("3.1. L'EHCVM 2021-2022 au Togo"),
  P([`L'EHCVM est une enquête nationale représentative réalisée par l'INSEED avec l'appui de la Banque mondiale et de la Commission de l'UEMOA (INSEED, 2022). Elle a été collectée en deux vagues, d'octobre 2021 à janvier 2022 puis d'avril à juillet 2022, afin de tenir compte de la saisonnalité de la consommation ; elle est donc désignée EHCVM 2021-2022. Son plan de sondage est stratifié (région × milieu) et à deux degrés (grappes puis ménages). L'échantillon comprend ${ent(E.menages)} ménages (${ent(E.rural)} ruraux et ${ent(E.urbain)} urbains) répartis dans ${E.grappes} grappes et six régions statistiques, et ${ent(E.individus)} individus ; pondéré, il représente environ ${fr(E.pop_representee / 1e6, 2)} millions de personnes.`, { fn: 1 }, ` L'indicateur de bien-être est la consommation annuelle par tête (pcexp) ; le seuil national de pauvreté est de ${ent(E.zref)} FCFA par personne et par an.`]),
  H2("3.2. Base de données relationnelle"),
  P(`Les fichiers Stata ont été intégrés dans une base SQLite normalisée (${T("base")}). Chaque ménage est identifié par la clé hhid = grappe × 100 + numéro du ménage, dont l'unicité et la correspondance avec la table des individus ont été vérifiées ; les contraintes de clés étrangères ne révèlent aucune violation. Les étiquettes Stata, codées en UTF-8, ont été décodées correctement, et l'âge des individus, renseigné directement seulement lorsque la date de naissance est inconnue, a été reconstitué à partir de l'année de naissance (aucune valeur manquante résiduelle).`),
  legende("Tableau", "base", "Structure de la base de données relationnelle EHCVM Togo 2021-2022"),
  tableau(["Table", "Clé primaire", "Clé(s) étrangère(s)", "Lignes", "Contenu"], [
    ["regions", "region_id", "–", "6", "Régions statistiques"], ["grappes", "grappe_id", "region_id", ent(E.grappes), "Grappes (unités primaires), milieu"],
    ["menages", "hhid", "grappe_id", ent(E.menages), "Pondération, taille, chef de ménage"], ["bien_etre", "hhid", "hhid", ent(E.menages), "Consommation, seuil, statut de pauvreté"],
    ["logement_actifs", "hhid", "hhid", ent(E.menages), "Logement, services, actifs, cheptel, chocs"], ["individus", "(hhid, membre_id)", "hhid", ent(E.individus), "Sexe, âge, lien de parenté, téléphone"],
  ], [1500, 1600, 1450, 900, 3622], { gauche: [4] }),
  source("Note : deux vues SQL agrègent les individus par ménage et assemblent la table d'analyse. Source : EHCVM 2021-2022, construction de l'auteur."),
  ...carte("carte_00_administrative.png", "admin", "Carte administrative : régions statistiques de l'EHCVM, préfectures et chefs-lieux", undefined, [
  H2("3.3. Cartographie SIG"),
  P(`Les résultats sont spatialisés à partir du fond des 37 préfectures du recensement de 2010 (RGPH4), en coordonnées WGS 84 reprojetées en UTM zone 31 Nord (EPSG:32631). Les six régions statistiques de l'EHCVM sont reconstituées par fusion des préfectures, le Grand Lomé correspondant à la commune de Lomé et à la préfecture du Golfe. Les 43 unités administratives déclarées dans l'EHCVM ont été appariées sans perte à 36 unités cartographiques. Chaque planche comporte un carroyage UTM de 50 km, une graticule géographique (coordonnées en degrés), une échelle graphique, une flèche du Nord, une légende, une fiche technique et un carton de localisation (${F("admin")}).`)], 540),
);
C_.push(
  H2("3.4. Mesure de la pauvreté et inférence"),
  P([`Les indices FGT sont calculés au niveau individuel, chaque ménage étant pondéré par w`, { t: "i", sub: true }, ` = hhweight`, { t: "i", sub: true }, ` × hhsize`, { t: "i", sub: true }, ` :`]),
  equation([sub([m("P")], [m("α")]), m(" = "), frac([somme([sub([m("w")], [m("i")]), sup([par([frac([m("z − "), sub([m("y")], [m("i")])], [m("z")])])], [m("α")]), m("·𝟙("), sub([m("y")], [m("i")]), m(" < z)")], [m("i=1")], [m("N")])],
    [somme([sub([m("w")], [m("i")])], [m("i=1")], [m("N")])]), m(",   α ∈ {0, 1, 2}")]),
  P([`où y`, { t: "i", sub: true }, ` est la consommation par tête et z le seuil. Ces indices sont des ratios de totaux pondérés ; leur variance est estimée par linéarisation de Taylor en tenant compte des strates h et des unités primaires (grappes) c :`]),
  equation([m("V̂("), sub([m("P")], [m("α")]), m(") = "), somme([frac([sub([m("n")], [m("h")])], [sub([m("n")], [m("h")]), m(" − 1")]), somme([sup([par([sub([m("u")], [m("hc")]), m(" − "), sub([m("ū")], [m("h")])])], [m("2")])], [m("c")], [m("")])], [m("h")], [m("")]),
    m(",   "), sub([m("u")], [m("hc")]), m(" = "), somme([frac([sub([m("w")], [m("i")]), par([sub([m("d")], [m("i")]), m(" − "), sub([m("P")], [m("α")])])], [m("Σ w")])], [m("i ∈ hc")], [m("")])]),
  P([`où d`, { t: "i", sub: true }, ` vaut 𝟙(y`, { t: "i", sub: true }, ` < z)·((z − y`, { t: "i", sub: true }, `)/z)`, { t: "α", sup: true }, `. L'effet de plan (rapport à la variance sous sondage aléatoire simple) mesure la perte de précision due au tirage en grappes. L'indice de Gini est calculé à partir de la courbe de Lorenz pondérée, et son erreur-type est obtenue par un bootstrap de 300 réplications des grappes à l'intérieur des strates :`]),
  equation([m("G = 1 − "), somme([par([sub([m("X")], [m("k")]), m(" − "), sub([m("X")], [m("k−1")])]), par([sub([m("Y")], [m("k")]), m(" + "), sub([m("Y")], [m("k−1")])])], [m("k=1")], [m("n")])]),
  H2("3.5. Modèles économétriques des déterminants"),
  P(`La probabilité qu'un ménage soit pauvre est modélisée par un logit :`),
  equation([m("Pr("), sub([m("pauvre")], [m("i")]), m(" = 1 | "), sub([m("x")], [m("i")]), m(") = Λ("), sub([m("x")], [m("i")]), m("′β) = "), frac([m("exp("), sub([m("x")], [m("i")]), m("′β)")], [m("1 + exp("), sub([m("x")], [m("i")]), m("′β)")])]),
  P([`Le vecteur x`, { t: "i", sub: true }, ` comprend le milieu et la région, le sexe, l'âge et l'éducation du chef de ménage, la taille et le ratio de dépendance, la part des membres disposant d'un téléphone, l'accès à l'électricité, à l'eau potable et à des toilettes saines, l'activité agricole et la superficie, et l'occurrence de chocs. Les erreurs-types sont groupées par grappe (Cameron et Miller, 2015) et les résultats sont exprimés en effets marginaux moyens (EMM). Six spécifications sont comparées : logit non pondéré, logit pondéré, probit pondéré, modèle de probabilité linéaire (MPL) pondéré, logit pondéré sans les variables de chocs (potentiellement endogènes) et régression pondérée du logarithme de la consommation, qui correspond au PMT classique.`]),
);
C_.push(
  H2("3.6. Apprentissage automatique"),
  P(`L'objectif est de classer les ménages selon leur statut de pauvreté à partir de 45 variables observables, sans variable de consommation (${T("vars")}).`),
  legende("Tableau", "vars", "Variables explicatives utilisées pour la prédiction"),
  tableau(["Groupe", "Variables", "Nombre"], [
    ["Localisation", "Région, milieu de résidence", "2"], ["Chef de ménage", "Sexe, âge, éducation, catégorie socioprofessionnelle, branche d'activité, situation matrimoniale", "6"],
    ["Démographie", "Taille, enfants < 15 ans, personnes ≥ 65 ans, ratio de dépendance, part des membres avec téléphone*", "5"],
    ["Logement et services", "Statut d'occupation, électricité (accès, réseau, solaire), eau potable (2 saisons), toilettes, évacuation des eaux, excréments et ordures, sol, murs, toit", "14"],
    ["Biens durables*", "Télévision, réfrigérateur, ordinateur, voiture, cuisinière, décodeur, fer électrique", "7"],
    ["Agriculture", "Superficie, gros et petits ruminants, porcs, volailles, lapins", "6"], ["Chocs", "Covariants (naturels, économiques, violence, autres) et idiosyncratiques (démographiques, économiques)", "6"],
  ], [1900, 6272, 900], { gauche: [1] }),
  source("Note : * variables jugées manipulables, exclues dans le « PMT robuste ». Source : EHCVM 2021-2022."),
  H3("Modèles"),
  P(`Cinq méthodes sont comparées. Le PMT classique estime par moindres carrés la relation entre le logarithme de la consommation et les variables observables ; le score de pauvreté est l'écart prédit au seuil :`),
  equation([m("ln "), sub([m("y")], [m("i")]), m(" = "), sub([m("x")], [m("i")]), m("′γ + "), sub([m("ε")], [m("i")]), m(" ,      "), sub([m("s")], [m("i")]), m(" = ln z − "), sub([m("x")], [m("i")]), m("′γ̂")]),
  P([`La régression logistique régularisée minimise une entropie croisée pondérée par classe, assortie d'une pénalité L2 (C = 0,5). Les poids de classe ω`, { t: "c", sub: true }, ` = N/(2N`, { t: "c", sub: true }, `) compensent le déséquilibre entre ménages pauvres et non pauvres :`]),
  equation([sub([m("min")], [m("β")]), m("  − "), somme([sub([m("ω")], [sub([m("y")], [m("i")])]), m("[ "), sub([m("y")], [m("i")]), m(" ln "), sub([m("p")], [m("i")]), m(" + (1 − "), sub([m("y")], [m("i")]), m(") ln(1 − "), sub([m("p")], [m("i")]), m(") ]")], [m("i=1")], [m("N")]),
    m(" + "), frac([sup([m("‖β‖")], [m("2")])], [m("2C")]), m(" ,     "), sub([m("p")], [m("i")]), m(" = Λ("), sub([m("x")], [m("i")]), m("′β)")]),
  P([`La forêt aléatoire (Breiman, 2001) moyenne B = 400 arbres de décision T`, { t: "b", sub: true }, `, chacun estimé sur un échantillon bootstrap avec un sous-ensemble aléatoire de variables à chaque nœud : p̂(x) = (1/B) Σ`, { t: "b", sub: true }, ` T`, { t: "b", sub: true }, `(x). Le gradient boosting (XGBoost, LightGBM) construit au contraire les arbres séquentiellement, chaque arbre f`, { t: "m", sub: true }, ` corrigeant les erreurs du modèle précédent avec un taux d'apprentissage η :`]),
  equation([sub([m("F")], [m("m")]), m("(x) = "), sub([m("F")], [m("m−1")]), m("(x) + η "), sub([m("f")], [m("m")]), m("(x)")]),
  equation([sup([m("ℒ")], [m("(m)")]), m(" ≈ "), somme([par([sub([m("g")], [m("i")]), m(" f("), sub([m("x")], [m("i")]), m(") + "), frac([m("1")], [m("2")]), sub([m("h")], [m("i")]), m(" f"), sup([par([sub([m("x")], [m("i")])])], [m("2")])])], [m("i")], [m("")]), m(" + γT + "), frac([m("λ")], [m("2")]), somme([sup([sub([m("w")], [m("j")])], [m("2")])], [m("j=1")], [m("T")])]),
  P([`où g`, { t: "i", sub: true }, ` et h`, { t: "i", sub: true }, ` sont les dérivées première et seconde de la perte logistique par rapport à la prédiction courante, T le nombre de feuilles de l'arbre et w`, { t: "j", sub: true }, ` le score de la feuille j. En notant G`, { t: "j", sub: true }, ` et H`, { t: "j", sub: true }, ` les sommes des g`, { t: "i", sub: true }, ` et h`, { t: "i", sub: true }, ` dans la feuille j, le score optimal et le gain d'une partition en deux feuilles gauche (L) et droite (R) s'écrivent :`]),
  equation([sup([sub([m("w")], [m("j")])], [m("*")]), m(" = − "), frac([sub([m("G")], [m("j")])], [sub([m("H")], [m("j")]), m(" + λ")]), m(" ,     Gain = "), frac([m("1")], [m("2")]),
    m("[ "), frac([sup([sub([m("G")], [m("L")])], [m("2")])], [sub([m("H")], [m("L")]), m(" + λ")]), m(" + "), frac([sup([sub([m("G")], [m("R")])], [m("2")])], [sub([m("H")], [m("R")]), m(" + λ")]), m(" − "),
    frac([sup([par([sub([m("G")], [m("L")]), m(" + "), sub([m("G")], [m("R")])])], [m("2")])], [sub([m("H")], [m("L")]), m(" + "), sub([m("H")], [m("R")]), m(" + λ")]), m(" ] − γ")]),
  P(`LightGBM (Ke et al., 2017) accélère cette procédure en discrétisant les variables en histogrammes, en faisant croître les arbres feuille par feuille (leaf-wise) plutôt que niveau par niveau, et en sous-échantillonnant les observations de faible gradient. Ses hyperparamètres (nombre d'arbres, taux d'apprentissage, nombre de feuilles, effectif minimal par feuille, régularisation λ, taux d'échantillonnage des lignes et des colonnes) sont choisis par une recherche aléatoire de 25 combinaisons évaluée en validation croisée par grappes. Les modèles sont implémentés avec scikit-learn (Pedregosa et al., 2011), XGBoost et LightGBM.`),
  H3("Protocole de validation et métriques"),
  P(`Le protocole principal est une validation croisée stratifiée à cinq plis construits par grappes (StratifiedGroupKFold) : tous les ménages d'une même grappe sont affectés au même pli, ce qui empêche un modèle d'apprendre les spécificités d'une localité et de les « retrouver » au test (Roberts et al., 2017). Les prédictions hors pli de tous les ménages servent à calculer l'aire sous la courbe ROC (AUC), probabilité qu'un ménage pauvre tiré au hasard reçoive un score supérieur à celui d'un ménage non pauvre, et le score de Brier, qui mesure la qualité des probabilités :`),
  equation([m("AUC = "), frac([m("1")], [sub([m("N")], [m("1")]), sub([m("N")], [m("0")])]), somme([somme([m("𝟙("), sub([m("s")], [m("i")]), m(" > "), sub([m("s")], [m("j")]), m(")")], [sub([m("y")], [m("j")]), m("=0")], [m("")])], [sub([m("y")], [m("i")]), m("=1")], [m("")]),
    m(" ,     Brier = "), frac([m("1")], [m("N")]), somme([sup([par([sub([m("p")], [m("i")]), m(" − "), sub([m("y")], [m("i")])])], [m("2")])], [m("i=1")], [m("N")])]),
  P([`L'AUC est aussi calculée en pondérant les ménages par les poids de sondage, et son incertitude est mesurée par un bootstrap de 500 réplications des grappes. Les prédictions sont interprétées par les valeurs SHAP (Lundberg et Lee, 2017), qui décomposent chaque prédiction f(x) = φ`, { t: "0", sub: true }, ` + Σ`, { t: "j", sub: true }, ` φ`, { t: "j", sub: true }, ` en contributions additives des variables, égales à leur valeur de Shapley :`]),
  equation([sub([m("φ")], [m("j")]), m(" = "), somme([frac([m("|S|! (|F| − |S| − 1)!")], [m("|F|!")]), m(" [ "), sub([m("f")], [m("x")]), m("(S ∪ {j}) − "), sub([m("f")], [m("x")]), m("(S) ]")], [m("S ⊆ F ∖ {j}")], [m("")])]),
  H3("Analyses de robustesse et ciblage"),
  P(`Quatre analyses renforcent la portée des résultats : (i) un modèle entraîné avec les pondérations de sondage ; (ii) un « PMT robuste » excluant les huit variables les plus faciles à manipuler (téléphone et biens durables) ; (iii) une validation « une région laissée de côté », qui mesure la transférabilité géographique ; (iv) une évaluation du ciblage à couverture fixe : les ménages sont classés par score décroissant et la population ciblée est fixée au taux de pauvreté pondéré (${fr(MA.couverture)} %), ce qui rend les modèles comparables à budget égal. On note E l'ensemble ciblé et π l'ensemble des pauvres :`),
  equation([m("Exclusion = 1 − "), frac([somme([sub([m("w")], [m("i")])], [m("i ∈ π ∩ E")], [m("")])], [somme([sub([m("w")], [m("i")])], [m("i ∈ π")], [m("")])]), m(" ,     Inclusion = "),
    frac([somme([sub([m("w")], [m("i")])], [m("i ∈ E ∖ π")], [m("")])], [somme([sub([m("w")], [m("i")])], [m("i ∈ E")], [m("")])])]),
  H2("3.7. Apprentissage profond"),
  P(`Deux architectures sont estimées avec PyTorch (Paszke et al., 2019) sur les mêmes plis par grappes. Dans chaque pli, 15 % des grappes d'apprentissage sont réservées à l'arrêt précoce, et les variables numériques sont imputées par la médiane puis standardisées avec les seuls paramètres de l'échantillon d'apprentissage.`),
  H3("Perceptron multicouche à plongements d'entités"),
  P([`Chaque variable catégorielle j à k`, { t: "j", sub: true }, ` modalités est représentée par un vecteur appris (plongement), extrait d'une matrice E`, { t: "j", sub: true }, ` ; la modalité 0 est réservée aux valeurs inconnues. Les plongements sont concaténés aux 37 variables numériques standardisées x̃ :`]),
  equation([sub([m("e")], [m("j")]), m(" = "), sub([m("E")], [m("j")]), m("["), sub([m("x")], [m("j")]), m("] ,   "), sub([m("E")], [m("j")]), m(" ∈ "), sup([m("ℝ")], [m("("), sub([m("k")], [m("j")]), m("+1)×"), sub([m("d")], [m("j")])])]),
  equation([sub([m("d")], [m("j")]), m(" = min(16, ⌊("), sub([m("k")], [m("j")]), m("+1)/2⌋) ,   "), sup([m("z")], [m("(0)")]), m(" = ["), sub([m("e")], [m("1")]), m(" ; … ; "), sub([m("e")], [m("8")]), m(" ; x̃] ∈ "), sup([m("ℝ")], [m("71")])]),
  P(`Trois couches cachées transforment ensuite ce vecteur ; chacune combine une transformation affine, une normalisation par lots (BN), l'activation SiLU et un dropout de taux q :`),
  equation([sup([m("h")], [m("(l)")]), m(" = "), sub([m("Dropout")], [m("q")]), m("( SiLU( BN( "), sup([m("W")], [m("(l)")]), sup([m("h")], [m("(l−1)")]), m(" + "), sup([m("b")], [m("(l)")]), m(" ) ) )")]),
  equation([m("SiLU(u) = u·σ(u) ,     BN(u) = γ "),
    frac([m("u − "), sub([m("μ")], [m("B")])], [new MathRadical({ children: [sup([sub([m("σ")], [m("B")])], [m("2")]), m(" + ε")] })]), m(" + β")]),
  P([`La sortie est une probabilité p`, { t: "i", sub: true }, ` = σ(w′h`, { t: "i", sub: true }, { t: "(3)", sup: true }, ` + b). Les paramètres sont estimés en minimisant une entropie croisée binaire dans laquelle les ménages pauvres reçoivent le poids π = N`, { t: "0", sub: true }, `/N`, { t: "1", sub: true }, ` :`]),
  equation([m("ℒ(θ) = − "), frac([m("1")], [m("N")]), somme([m("[ π "), sub([m("y")], [m("i")]), m(" ln "), sub([m("p")], [m("i")]), m(" + (1 − "), sub([m("y")], [m("i")]), m(") ln(1 − "), sub([m("p")], [m("i")]), m(") ]")], [m("i=1")], [m("N")])]),
  P(`La largeur des couches (64, 128 ou 256 neurones, la troisième couche ayant une largeur moitié) et le taux de dropout (0,1 ou 0,3) sont choisis par une grille de six configurations évaluées en validation croisée par grappes (${F("smlp")}).`),
  ...figure("schema_mlp.png", "smlp", "Architecture du perceptron multicouche à plongements d'entités", 600, "Source : auteur."),
  H3("FT-Transformer"),
  P(`Le FT-Transformer (Gorishniy et al., 2021) transforme chaque variable en un jeton de dimension d = 32 : projection linéaire pour les variables numériques, plongement pour les catégorielles. Un jeton appris [CLS] est ajouté en tête de la séquence :`),
  equation([sub([m("t")], [m("j")]), m(" = "), sub([m("x")], [m("j")]), sub([m("W")], [m("j")]), m(" + "), sub([m("b")], [m("j")]), m("  (numérique) ,   "), sub([m("t")], [m("j")]), m(" = "), sub([m("E")], [m("j")]), m("["), sub([m("x")], [m("j")]), m("] + "), sub([m("b")], [m("j")]), m("  (catégorielle)")]),
  equation([sup([m("T")], [m("(0)")]), m(" = ["), sub([m("t")], [m("CLS")]), m(" ; "), sub([m("t")], [m("1")]), m(" ; … ; "), sub([m("t")], [m("45")]), m("] ∈ "), sup([m("ℝ")], [m("46×32")])]),
  P([`Le cœur du modèle est l'auto-attention multi-têtes (Vaswani et al., 2017), qui permet à chaque variable de pondérer l'information apportée par toutes les autres. Avec H = 4 têtes de dimension d`, { t: "k", sub: true }, ` = d/H = 8 :`]),
  equation([m("Attention(Q, K, V) = softmax"), par([frac([m("Q"), sup([m("K")], [m("⊤")])], [new MathRadical({ children: [sub([m("d")], [m("k")])] })])]), m(" V")]),
  equation([m("MHA(T) = ["), sub([m("head")], [m("1")]), m(" ; … ; "), sub([m("head")], [m("H")]), m("] "), sup([m("W")], [m("O")]), m(" ,   "), sub([m("head")], [m("h")]), m(" = Attention(T"), sup([sub([m("W")], [m("h")])], [m("Q")]), m(", T"), sup([sub([m("W")], [m("h")])], [m("K")]), m(", T"), sup([sub([m("W")], [m("h")])], [m("V")]), m(")")]),
  P([`Chacun des deux blocs d'encodeur applique une normalisation de couche (LN) avant l'attention et avant un réseau feed-forward à activation GELU, avec des connexions résiduelles ; la prédiction est lue sur le jeton [CLS] de la dernière couche, p`, { t: "i", sub: true }, ` = σ(w′LN(T`, { t: "CLS", sub: true }, `) + b) :`]),
  equation([m("T′ = T + MHA(LN(T)) ,     T″ = T′ + FFN(LN(T′))")]),
  equation([m("FFN(u) = "), sub([m("W")], [m("2")]), m(" GELU("), sub([m("W")], [m("1")]), m("u + "), sub([m("b")], [m("1")]), m(") + "), sub([m("b")], [m("2")])]),
  P(`Le FT-Transformer compte ${ent(FT.parametres)} paramètres, avec un réseau feed-forward de dimension 64 et un dropout de 0,15.`),
  ...figure("schema_ft_transformer.png", "sftt", "Architecture du FT-Transformer (tokenisation des variables et encodeur Transformer)", 600, "Source : auteur, d'après Gorishniy et al. (2021)."),
  H3("Optimisation, arrêt précoce et interprétation"),
  P([`Les deux réseaux sont entraînés par mini-lots de 256 ménages avec l'optimiseur AdamW (Loshchilov et Hutter, 2019), qui découple la décroissance des poids (λ) de la mise à jour adaptative du gradient g`, { t: "t", sub: true }, ` :`]),
  equation([sub([m("m")], [m("t")]), m(" = "), sub([m("β")], [m("1")]), sub([m("m")], [m("t−1")]), m(" + (1 − "), sub([m("β")], [m("1")]), m(") "), sub([m("g")], [m("t")]), m(" ,   "), sub([m("v")], [m("t")]), m(" = "), sub([m("β")], [m("2")]), sub([m("v")], [m("t−1")]), m(" + (1 − "), sub([m("β")], [m("2")]), m(") "), sup([sub([m("g")], [m("t")])], [m("2")])]),
  equation([sub([m("θ")], [m("t")]), m(" = "), sub([m("θ")], [m("t−1")]), m(" − "), sub([m("η")], [m("t")]), par([frac([sub([m("m̂")], [m("t")])], [new MathRadical({ children: [sub([m("v̂")], [m("t")])] }), m(" + ε")]), m(" + λ "), sub([m("θ")], [m("t−1")])])]),
  P([`Le taux d'apprentissage η`, { t: "t", sub: true }, ` suit une politique « one-cycle » (Smith et Topin, 2019) : il croît de η`, { t: "max", sub: true }, `/25 à η`, { t: "max", sub: true }, ` pendant les 30 premiers pour cent des itérations, puis décroît selon un cosinus, η`, { t: "t", sub: true }, ` = η`, { t: "min", sub: true }, ` + ½(η`, { t: "max", sub: true }, ` − η`, { t: "min", sub: true }, `)(1 + cos πτ), où τ ∈ [0, 1] est l'avancement de la phase descendante (η`, { t: "max", sub: true }, ` = 3·10⁻³ pour le MLP, 10⁻³ pour le FT-Transformer). La norme des gradients est écrêtée à 1. Après chaque époque, l'AUC est calculée sur les grappes de validation ; l'entraînement s'arrête après P époques sans amélioration (P = 12 pour le MLP, 10 pour le FT-Transformer) et les poids de la meilleure époque sont conservés, θ* = argmax`, { t: "e", sub: true }, ` AUC`, { t: "val", sub: true }, `(θ`, { t: "e", sub: true }, `).`]),
  P([`Deux outils complètent l'analyse. L'ensemble par moyenne des rangs combine M modèles, s`, { t: "i", sub: true }, { t: "ens", sup: true }, ` = (1/M) Σ`, { t: "m", sub: true }, ` r`, { t: "m", sub: true }, `(i)/N, où r`, { t: "m", sub: true }, `(i) est le rang du ménage i selon le modèle m ; il est insensible aux différences d'échelle entre scores. L'importance attentionnelle de la variable j est la part moyenne d'attention que le jeton [CLS] lui accorde dans la dernière couche, a`, { t: "j", sub: true }, ` = (1/N) Σ`, { t: "i", sub: true }, ` A`, { t: "i", sub: true }, `(CLS → j), moyennée sur les quatre têtes et les cinq modèles de validation.`]),
);

// ---- 4. Résultats
const descL = R.descriptives.map((r) => {
  const pv = /Accès|Eau|Toilettes|Possède|Part des/.test(r.var), k = pv ? 100 : 1, d = r.var.includes("FCFA") ? 0 : (pv ? 1 : 2);
  return [pv ? r.var + " (%)" : r.var, fr(r.ensemble * k, d), fr(r.pauvres * k, d), fr(r.non_pauvres * k, d), r.p < 0.001 ? "< 0,001" : fr(r.p, 3)];
});
C_.push(H1("4. Résultats"),
  H2("4.1. Caractéristiques des ménages"),
  P(`Les ménages pauvres sont plus grands (${fr(R.descriptives[0].pauvres)} personnes contre ${fr(R.descriptives[0].non_pauvres)}), comptent davantage d'enfants et supportent un ratio de dépendance plus élevé (${fr(R.descriptives[3].pauvres, 2)} contre ${fr(R.descriptives[3].non_pauvres, 2)}) (${T("desc")}). Leur accès aux services est beaucoup plus faible : ${pct(R.descriptives[5].pauvres)} % ont l'électricité contre ${pct(R.descriptives[5].non_pauvres)} % des non-pauvres, et ${pct(R.descriptives[7].pauvres)} % des toilettes saines contre ${pct(R.descriptives[7].non_pauvres)} %. Toutes les différences sont significatives à 1 %, sauf l'âge du chef de ménage.`),
  legende("Tableau", "desc", "Caractéristiques moyennes pondérées selon le statut de pauvreté"),
  tableau(["Variable", "Ensemble", "Pauvres", "Non pauvres", "p-valeur"], descL, [3872, 1250, 1250, 1350, 1350]),
  source("Note : moyennes pondérées (poids individuel) ; test t de Welch. Source : EHCVM 2021-2022, calculs de l'auteur."),
  P(`La population est très jeune : l'âge médian est de ${fr(D0.age_median, 0)} ans, ${fr(D0.part_moins15)} % des individus ont moins de 15 ans et ${fr(D0.part_65plus)} % ont 65 ans ou plus (${F("pyr")}). Les femmes représentent ${fr(D0.part_femmes)} % des individus et dirigent ${fr(D0.cm_femmes)} % des ménages.`),
  ...figure("pyramide_ages.png", "pyr", "Pyramide des âges de l'échantillon", 390),
);
const fgtL = ["Togo", "Urbain", "Rural", "Grand Lomé", "Maritime", "Plateaux", "Centrale", "Kara", "Savanes"].map((g) => {
  const r = IC(g); return [g, fr(r.p0), `[${fr(r.p0_lo)} ; ${fr(r.p0_hi)}]`, fr(r.p0_deff, 2), fr(r.p1), `(${fr(r.p1_se)})`, fr(r.p2), `(${fr(r.p2_se)})`, ent(r.n)];
});
C_.push(
  H2("4.2. Incidence, profondeur et sévérité de la pauvreté"),
  P(`En 2021-2022, ${fr(tg.p0)} % de la population vit sous le seuil national (IC à 95 % : ${fr(tg.p0_lo)}–${fr(tg.p0_hi)} %) (${T("fgt")}). L'effet de plan de ${fr(tg.p0_deff, 2)} indique que le tirage en grappes double environ la variance par rapport à un sondage aléatoire simple : ignorer le plan de sondage conduirait à des intervalles trop étroits. La pauvreté est d'abord rurale (${fr(ru.p0)} % contre ${fr(ur.p0)} % en milieu urbain), et sa profondeur y est plus de trois fois supérieure.`),
  P(`La carte de l'incidence (${F("cp0")}) et le graphique des intervalles de confiance (${F("p0ic")}) montrent un gradient nord-sud. Les Savanes (${fr(sav.p0)} % ; IC : ${fr(sav.p0_lo)}–${fr(sav.p0_hi)}) et le Grand Lomé (${fr(gl.p0)} %) se distinguent nettement de toutes les autres régions. En revanche, les intervalles de la Maritime, des Plateaux, de la Centrale et de la Kara se chevauchent largement : leurs différences ne sont pas statistiquement établies, ce qu'un classement fondé sur les seules estimations ponctuelles masquerait. La profondeur et la sévérité (${F("cp1")} et ${F("cp2")}) accentuent la position défavorable des Savanes et de la Kara.`),
  legende("Tableau", "fgt", "Indices de pauvreté FGT et précision des estimations (en %)"),
  tableau(["Groupe", "P0", "IC à 95 %", "Effet de plan", "P1", "(é.-t.)", "P2", "(é.-t.)", "Ménages"], fgtL, [1300, 800, 1500, 950, 800, 850, 800, 850, 1222], { gras: (i) => i === 0, fond: (i) => i < 3 }),
  source("Note : erreurs-types par linéarisation de Taylor (strates région × milieu, unités primaires = grappes). Source : EHCVM 2021-2022, calculs de l'auteur."),
  ...figure("p0_ic95_regions.png", "p0ic", "Incidence de la pauvreté par région : estimations et intervalles de confiance à 95 %", 520),
  P(`La pauvreté diminue fortement avec l'instruction du chef de ménage (${T("educ")}) : elle touche ${fr(ed("Aucun").P0)} % des personnes vivant dans un ménage dont le chef n'a aucune instruction, contre ${fr(ed("Supérieur").P0)} % lorsque le chef a fait des études supérieures. L'incidence est légèrement plus faible dans les ménages dirigés par une femme (${fr(get(R.fgt_sexe, "groupe", "Féminin").P0)} %) que dans ceux dirigés par un homme (${fr(get(R.fgt_sexe, "groupe", "Masculin").P0)} %), en lien avec leur plus petite taille. La distribution de la consommation (${F("dist")}) confirme le décalage entre milieux.`),
  legende("Tableau", "educ", "Pauvreté selon le niveau d'instruction et le sexe du chef de ménage (en %)"),
  tableau(["Caractéristique du chef de ménage", "P0", "P1", "Ménages"], [...R.fgt_educ.map((r) => ["Éducation : " + r.groupe, fr(r.P0), fr(r.P1), ent(r.n)]), ...R.fgt_sexe.map((r) => ["Sexe : " + r.groupe, fr(r.P0), fr(r.P1), ent(r.n)])], [4272, 1500, 1500, 1800]),
  source("Source : EHCVM 2021-2022, calculs de l'auteur."),
  ...figure("distribution_consommation.png", "dist", "Distribution du logarithme de la consommation par tête selon le milieu et la région", 600),
  ...carte("carte_01_p0.png", "cp0", "Incidence de la pauvreté (P0) par région et intervalles de confiance à 95 %"),
  ...carte("carte_02_p1.png", "cp1", "Profondeur de la pauvreté (P1) par région"),
  ...carte("carte_03_p2.png", "cp2", "Sévérité de la pauvreté (P2) par région"),
);
C_.push(
  H2("4.3. Inégalités de consommation"),
  P(`L'indice de Gini vaut ${fr(tg.gini, 3)} (é.-t. ${fr(tg.gini_se, 3)}) au niveau national (${T("gini")}, ${F("lorenz")} et ${F("cgini")}). Les inégalités sont plus fortes en milieu urbain (${fr(ur.gini, 3)}) qu'en milieu rural (${fr(ru.gini, 3)}) ; l'écart est significatif, les intervalles ne se recoupant pas. Les 20 % les plus aisés réalisent ${fr(gT.q5)} % de la consommation totale contre ${fr(gT.q1)} % pour les 20 % les plus pauvres.`),
  legende("Tableau", "gini", "Indicateurs d'inégalité de la consommation par tête"),
  tableau(["Groupe", "Gini", "IC à 95 %", "Part du Q1 (%)", "Part du Q5 (%)", "Q5/Q1"], R.inegalites.map((r) => {
    const c = IC(r.groupe); return [r.groupe, fr(r.gini, 3), `[${fr(c.gini_lo, 3)} ; ${fr(c.gini_hi, 3)}]`, fr(r.q1), fr(r.q5), fr(r.ratio)];
  }), [1872, 1200, 1900, 1400, 1400, 1300], { gras: (i) => i === 0, fond: (i) => i < 3 }),
  source("Note : IC par bootstrap des grappes dans les strates (300 réplications). Source : EHCVM 2021-2022, calculs de l'auteur."),
  ...figure("lorenz_gini.png", "lorenz", "Courbes de Lorenz de la consommation par tête", 360),
  ...carte("carte_04_gini.png", "cgini", "Indice de Gini de la consommation par tête par région"),
);
C_.push(
  H2("4.4. Niveau de vie et accès aux services"),
  P(`La consommation moyenne par tête varie de ${ent(FG("Savanes").conso)} FCFA dans les Savanes à ${ent(FG("Grand Lomé").conso)} FCFA dans le Grand Lomé (${F("cconso")}). L'accès à l'électricité du réseau atteint ${fr(get(R.acces, "groupe", "Grand Lomé")["Électricité"])} % de la population du Grand Lomé, mais ${fr(get(R.acces, "groupe", "Savanes")["Électricité"])} % dans les Savanes (${T("acces")}, ${F("heat")} et ${F("celec")}). Les corrélations (${F("corr")}) associent un niveau de vie plus élevé à l'équipement téléphonique (0,59), à l'électricité (0,41) et à une plus petite taille de ménage (−0,45).`),
  legende("Tableau", "acces", "Accès aux services et possession d'actifs par région (en % de la population)"),
  tableau(["Région", ...R.acces_cols.map((c) => c.replace(" (membres)", "*"))], R.acces.map((r) => [r.groupe, ...R.acces_cols.map((c) => fr(r[c], 1))]),
    [1352, 960, 960, 960, 960, 960, 960, 960, 1000], { taille: 15, gras: (i) => i === R.acces.length - 1 }),
  source("Note : * part moyenne des membres possédant un téléphone. Source : EHCVM 2021-2022, calculs de l'auteur."),
  ...figure("heatmap_actifs.png", "heat", "Accès aux services et possession d'actifs par région (%)", 600),
  ...figure("correlations.png", "corr", "Matrice de corrélation entre caractéristiques des ménages", 450),
  ...carte("carte_05_conso.png", "cconso", "Consommation annuelle moyenne par tête par région (milliers de FCFA)"),
  ...carte("carte_06_electricite.png", "celec", "Accès à l'électricité du réseau par région"),
  ...carte("carte_08_p0_prefectures.png", "cpref", "Incidence de la pauvreté par préfecture (estimations indicatives)", undefined, [
  H2("4.5. Hétérogénéité infrarégionale"),
  P(`La carte préfectorale (${F("cpref")} et ${T("pref")} en annexe) révèle une forte hétérogénéité à l'intérieur des régions : l'incidence varie de ${ent(Math.min(...PREF.map((p) => p.p0)))} % à ${ent(Math.max(...PREF.map((p) => p.p0)))} %. Plusieurs préfectures du nord de la Kara et des Savanes, ainsi que l'extrême est de la Maritime, dépassent 75 %, tandis que d'autres, dans les Plateaux, la Kara et la Maritime, se situent sous 40 %. L'EHCVM n'étant pas représentative au niveau préfectoral (de ${ent(Math.min(...PREF.map((p) => p.n)))} à ${ent(Math.max(...PREF.map((p) => p.n)))} ménages par unité), ces valeurs sont indicatives ; elles suggèrent néanmoins qu'un ciblage géographique fondé sur les seules régions laisserait de côté des poches de pauvreté importantes.`)], 520),
);

const logitL = R.logit.map((r) => [r.var, `${fr(r.coef, 3)}${et(r.p)}`, `(${fr(r.se, 3)})`, fr(r.OR, 3), `${fr(100 * r.ame, 1)}${et(r.ame_p)}`]);
const COLS = RB.specs_cols;
const specL = RB.specs.map((r) => [r.var, ...COLS.map((c) => (r[c] === undefined ? "–" : `${fr((c.includes("MCO") ? 100 : 100) * r[c], 1)}${et(r[c + "_p"])}`))]);
C_.push(
  H2("4.6. Déterminants de la pauvreté"),
  P(`Le ${T("logit")} et la ${F("ame")} présentent le modèle logit de référence (pseudo-R² = ${fr(LS.pseudo_r2, 3)} ; AUC = ${fr(LS.auc, 3)}). Toutes choses égales par ailleurs, un chef de ménage diplômé du supérieur réduit la probabilité d'être pauvre de ${fr(-100 * lg("Éducation CM : Supérieur").ame)} points de pourcentage par rapport à un chef sans instruction. Chaque membre supplémentaire l'accroît de ${fr(100 * lg("Taille du ménage").ame)} points et une unité de ratio de dépendance de ${fr(100 * lg("Ratio de dépendance").ame)} points. L'électricité (${fr(100 * lg("Électricité (réseau)").ame)} points), les toilettes saines (${fr(100 * lg("Toilettes saines").ame)}) et l'eau potable (${fr(100 * lg("Eau potable").ame)}) sont associées à une moindre pauvreté. Passer de 0 à 100 % de membres équipés d'un téléphone réduit la probabilité d'être pauvre de ${fr(-100 * lg("Part des membres avec téléphone").ame)} points. Les ménages agricoles sont plus exposés (+${fr(100 * lg("Ménage agricole").ame)} points), mais l'effet diminue avec la superficie. À caractéristiques égales, le milieu rural et le sexe du chef n'ont plus d'effet significatif.`),
  legende("Tableau", "logit", "Déterminants de la probabilité d'être pauvre : modèle logit de référence"),
  tableau(["Variable", "Coefficient", "(É.-t.)", "Rapport de chances", "EMM (points de %)"], logitL, [3672, 1300, 1100, 1400, 1600], { taille: 16, coupable: true }),
  source(`Note : ${ent(LS.n)} ménages ; erreurs-types groupées par grappe (${LS.grappes}) ; références : Grand Lomé, chef sans instruction. *** p < 0,01 ; ** p < 0,05 ; * p < 0,1. Source : EHCVM 2021-2022, estimations de l'auteur.`),
  ...figure("logit_effets_marginaux.png", "ame", "Effets marginaux moyens sur la probabilité d'être pauvre (IC à 95 %)", 500),
  P(`Le ${T("specs")} éprouve la robustesse de ces résultats. Les effets de la taille du ménage, du ratio de dépendance, du téléphone, de l'électricité, de l'assainissement, de l'eau, de l'activité agricole et de la superficie sont de même signe et significatifs à 5 % dans les cinq modèles de probabilité, qu'ils soient pondérés ou non, logit, probit ou linéaires. Il en va de même pour l'éducation du chef à partir du second cycle du secondaire, tandis que l'effet du premier cycle perd sa significativité dans les modèles pondérés. La pondération accroît la magnitude de certains effets, notamment celui du téléphone (de ${fr(-100 * specP("Part des membres avec téléphone", "(1) Logit"), 1)} à ${fr(-100 * specP("Part des membres avec téléphone", "(2) Logit pondéré"), 1)} points). Le retrait des chocs (colonne 5), potentiellement endogènes, ne modifie pas les autres coefficients. La régression du logarithme de la consommation (colonne 6, R² = ${fr(RB.specs_stats.r2_mco, 3)}) donne des coefficients de signe opposé et cohérent. Elle révèle en outre une consommation plus faible en milieu rural (${fr(100 * specP("Milieu rural", "(6) MCO log(conso.)"), 1)} %) et dans les ménages dirigés par une femme (${fr(100 * specP("Chef de ménage femme", "(6) MCO log(conso.)"), 1)} %), à caractéristiques égales, sans effet significatif sur la probabilité de franchir le seuil. Les chocs restent associés négativement à la pauvreté, ce qui conforte l'hypothèse d'un biais de déclaration plutôt que d'un effet protecteur.`),
  legende("Tableau", "specs", "Robustesse des déterminants : effets marginaux moyens selon six spécifications (points de %)"),
  tableau(["Variable", "(1) Logit", "(2) Logit pondéré", "(3) Probit pondéré", "(4) MPL pondéré", "(5) Sans chocs", "(6) MCO log(conso.)"], specL, [2572, 1080, 1080, 1080, 1080, 1080, 1100], { taille: 14, coupable: true }),
  source(`Note : colonnes (1) à (5) : effets marginaux moyens sur la probabilité d'être pauvre ; colonne (6) : coefficients × 100 (variation en % de la consommation). Pondération par le poids individuel normalisé ; erreurs-types groupées par grappe. *** p < 0,01 ; ** p < 0,05 ; * p < 0,1. Source : EHCVM 2021-2022, estimations de l'auteur.`),
);

const validL = MA.validation.map((r) => [r.modele, fr(r.auc_aleatoire, 3), fr(r.auc_grappes, 3), fr(r.auc_grappes_sd, 3), fr(r.auc_grappes_pond, 3), fr(r.ap, 3), r.brier == null ? "–" : fr(r.brier, 3)]);
validL.push(["LightGBM entraîné pondéré", "–", fr(MA.lgbm_pondere.auc_grappes, 3), "–", fr(MA.lgbm_pondere.auc_grappes_pond, 3), "–", "–"]);
C_.push(
  H2("4.7. Prédiction de la pauvreté par apprentissage automatique"),
  H3("Validation par grappes et calibration"),
  P(`Le ${T("valid")} et la ${F("valid")} comparent la validation aléatoire et la validation par grappes. Pour tous les modèles, l'AUC diminue lorsque les grappes sont séparées (par exemple de ${fr(V("LightGBM").auc_aleatoire, 3)} à ${fr(V("LightGBM").auc_grappes, 3)} pour LightGBM et de ${fr(V("Forêt aléatoire").auc_aleatoire, 3)} à ${fr(V("Forêt aléatoire").auc_grappes, 3)} pour la forêt aléatoire) : la validation aléatoire surestimait légèrement les performances, surtout pour les modèles les plus flexibles. LightGBM optimisé reste le meilleur modèle (AUC = ${fr(V("LightGBM").auc_grappes, 3)}), suivi de XGBoost (${fr(V("XGBoost").auc_grappes, 3)}). Le PMT linéaire classique (${fr(V("PMT classique (MCO)").auc_grappes, 3)}) et la régression logistique (${fr(V("Régression logistique").auc_grappes, 3)}) en sont proches. Les AUC pondérées par les poids de sondage sont inférieures de 1,2 à 1,6 point, ce qui reflète une discrimination plus difficile dans les strates les plus peuplées ; entraîner LightGBM avec les pondérations ne l'améliore pas.`),
  legende("Tableau", "valid", "Performances hors échantillon selon le schéma de validation"),
  tableau(["Modèle", "AUC aléatoire", "AUC grappes", "(é.-t. plis)", "AUC grappes pondérée", "Précision moyenne", "Brier"], validL, [2272, 1100, 1100, 1000, 1300, 1200, 1100], { gras: (i) => i === 4 }),
  source("Note : validation croisée stratifiée à 5 plis ; « grappes » : tous les ménages d'une grappe dans le même pli. Source : EHCVM 2021-2022, estimations de l'auteur."),
  ...figure("ml_validation_grappes.png", "valid", "AUC hors échantillon : validation aléatoire et validation par grappes", 500),
  P(`Les courbes ROC, précision-rappel et de fiabilité (${F("rocpr")}) complètent le diagnostic. Les modèles entraînés avec une pondération équilibrée des classes surestiment systématiquement la probabilité d'être pauvre (points au-dessous de la diagonale) : leurs scores ordonnent bien les ménages mais ne doivent pas être lus comme des probabilités sans recalibration. Ce point a une conséquence pratique majeure pour l'estimation de taux de pauvreté à partir de prédictions.`),
  ...figure("ml_roc_pr_calibration.png", "rocpr", "Courbes ROC, précision-rappel et diagrammes de fiabilité (validation par grappes)", 600),
  H3("Interprétation"),
  P(`Les valeurs SHAP (${T("shap")}, ${F("shap")}) placent en tête la part des membres disposant d'un téléphone (${fr(sh[0].part)} % de l'importance) et la taille du ménage (${fr(sh[1].part)} %), suivies de la télévision, de l'électricité et du nombre d'enfants. Les graphiques de dépendance (${F("shapdep")}) révèlent des effets non linéaires. L'effet de l'équipement téléphonique est presque linéaire et change de signe autour de 45 % de membres équipés. La taille du ménage devient un facteur de pauvreté à partir de quatre personnes ; sa contribution croît jusqu'à une dizaine de membres puis plafonne. La superficie agricole n'est protectrice qu'au-delà d'environ quatre hectares, les micro-exploitations étant au contraire associées à une probabilité accrue de pauvreté. L'âge du chef de ménage présente un profil en U inversé : risque plus faible entre 25 et 40 ans, plus élevé entre 45 et 75 ans.`),
  legende("Tableau", "shap", "Les 15 variables les plus influentes selon l'importance SHAP moyenne"),
  tableau(["Rang", "Variable", "|SHAP| moyen", "Part (%)"], sh.map((r, i) => [String(i + 1), r.var, fr(r.importance, 3), fr(r.part)]), [900, 4572, 1800, 1800], { gauche: [1] }),
  source("Source : estimations de l'auteur (LightGBM, échantillon test)."),
  ...figure("ml_shap.png", "shap", "Valeurs SHAP des 15 variables les plus influentes", 420),
  ...figure("ml_shap_dependance.png", "shapdep", "Graphiques de dépendance SHAP : effets non linéaires de quatre variables", 560),
);
C_.push(
  H3("Robustesse à la manipulation et transférabilité géographique"),
  P(`Exclure les huit variables manipulables (${T("robuste")}) réduit l'AUC de ${fr(V("LightGBM").auc_grappes, 3)} à ${fr(robL.auc_robuste, 3)} pour LightGBM et de ${fr(rob("Régression logistique").auc_complet, 3)} à ${fr(rob("Régression logistique").auc_robuste, 3)} pour la régression logistique. La perte, d'environ deux points, est le prix d'un ciblage moins vulnérable aux comportements stratégiques. Le modèle conserve un pouvoir discriminant élevé grâce aux caractéristiques démographiques, au logement et à l'agriculture.`),
  legende("Tableau", "robuste", "PMT complet et PMT robuste (sans variables manipulables) : AUC, validation par grappes"),
  tableau(["Modèle", "PMT complet", "PMT robuste", "Écart (points)"], MA.pmt_robuste.map((r) => [r.modele, fr(r.auc_complet, 3), fr(r.auc_robuste, 3), fr(100 * (r.auc_robuste - r.auc_complet), 1)]), [3072, 2000, 2000, 2000]),
  source("Note : variables exclues : part des membres avec téléphone, télévision, réfrigérateur, ordinateur, voiture, cuisinière, décodeur, fer électrique. Source : estimations de l'auteur."),
  P(`La validation « une région laissée de côté » (${T("loro")}) montre que les modèles se transfèrent bien d'une région à l'autre en termes de classement : l'AUC de LightGBM varie de ${fr(loroMin.auc_lgbm, 3)} (${loroMin.region}) à ${fr(loroMax.auc_lgbm, 3)} (${loroMax.region}). En revanche, le taux de pauvreté prédit par la règle « probabilité ≥ 0,5 » s'écarte fortement du taux observé (par exemple ${fr(get(MA.loro, "region", "Plateaux").p0_pred)} % prédits contre ${fr(get(MA.loro, "region", "Plateaux").p0_obs)} % observés dans les Plateaux), en raison de la mauvaise calibration des modèles pondérés par classe. Ces modèles conviennent pour ordonner des ménages, pas pour estimer des taux de pauvreté locaux.`),
  legende("Tableau", "loro", "Transférabilité géographique : validation « une région laissée de côté »"),
  tableau(["Région de test", "Ménages", "AUC LightGBM", "AUC logit", "P0 observé (%)", "P0 prédit (%)"], MA.loro.map((r) => [r.region, ent(r.n), fr(r.auc_lgbm, 3), fr(r.auc_logit, 3), fr(r.p0_obs), fr(r.p0_pred)]), [1872, 1200, 1500, 1400, 1550, 1550]),
  source("Note : modèle entraîné sur les cinq autres régions ; P0 prédit = part pondérée des ménages de probabilité ≥ 0,5. Source : estimations de l'auteur."),
  H3("Erreurs de ciblage à couverture fixe"),
  P(`À couverture égale au taux de pauvreté (${fr(MA.couverture)} % de la population ciblée), les erreurs d'exclusion et d'inclusion sont presque identiques par construction (${T("ciblage")}). LightGBM exclut ${fr(exclLG)} % des pauvres contre ${fr(exclPMT)} % pour le PMT linéaire, un gain inférieur à un point. Le PMT robuste porte l'exclusion à ${fr(get(MA.ciblage, "modele", "LightGBM (robuste)").exclusion)} %. Les courbes de ciblage (${F("courbcib")}) montrent que l'erreur d'exclusion diminue rapidement avec la couverture, ce qui en fait le principal levier d'action. La carte des erreurs (${F("cexcl")}, ${T("cibreg")}) montre que, sous une règle nationale unique, l'exclusion est très forte dans le Grand Lomé (${fr(cibR("Grand Lomé").exclusion)} %), où les pauvres urbains ressemblent aux non-pauvres sur les variables observables, et faible dans les Savanes (${fr(cibR("Savanes").exclusion)} %).`),
  legende("Tableau", "ciblage", "Erreurs de ciblage pondérées à couverture fixe (en %)"),
  tableau(["Modèle", "Erreur d'exclusion", "Erreur d'inclusion"], MA.ciblage.map((r) => [r.modele, fr(r.exclusion), fr(r.inclusion)]), [4272, 2400, 2400], { gras: (i) => MA.ciblage[i].modele === "LightGBM" }),
  source(`Note : couverture fixée au taux de pauvreté pondéré (${fr(MA.couverture)} %) ; prédictions hors pli (validation par grappes) ; erreurs pondérées par le poids individuel. Source : estimations de l'auteur.`),
  ...figure("ml_courbes_ciblage.png", "courbcib", "Courbes de ciblage : erreur d'exclusion selon la part de la population ciblée", 480),
  legende("Tableau", "cibreg", "Ciblage par région sous une règle nationale unique (LightGBM, en %)"),
  tableau(["Région", "P0 observé", "Population ciblée", "Erreur d'exclusion"], MA.ciblage_region.map((r) => [r.region, fr(r.p0), fr(r.taux_cible), fr(r.exclusion)]), [2772, 2100, 2100, 2100]),
  source("Source : estimations de l'auteur."),
  ...carte("carte_07_exclusion.png", "cexcl", "Erreur d'exclusion du ciblage par LightGBM selon la région (règle nationale unique)"),
  H3("Typologie des ménages"),
  P(`La classification non supervisée (ACP et k-moyennes) distingue deux profils (${T("km")}, ${F("acp")}) : un groupe urbain et équipé (${ent(km0.n)} ménages, ${pct(km0.pauv)} % de pauvres) et un groupe rural, plus nombreux et peu équipé (${ent(km1.n)} ménages, ${pct(km1.pauv)} % de pauvres).`),
  legende("Tableau", "km", "Profils des ménages issus de la classification par k-moyennes"),
  tableau(["Profil", "Ménages", "Pauvreté (%)", "Taille", "Urbain (%)", "Électricité (%)", "TV (%)", "Téléphone (%)", "Conso. médiane"],
    [km0, km1].map((k, i) => [i === 0 ? "Urbain équipé" : "Rural peu équipé", ent(k.n), pct(k.pauv), fr(k.taille, 1), pct(k.urbain), pct(k.elec), pct(k.tv), pct(k.tel), ent(k.conso)]),
    [1450, 900, 1050, 800, 950, 1050, 850, 1000, 1022], { taille: 15 }),
  source("Note : statistiques non pondérées. Source : EHCVM 2021-2022, calculs de l'auteur."),
  ...figure("ml_acp_kmeans.png", "acp", "Typologie des ménages : projection sur les axes de l'ACP et groupes des k-moyennes", 420),
);

const grilleL = DL.mlp_grille.map((r) => [`${r.largeur}-${r.largeur}-${r.largeur / 2}`, fr(r.dropout, 1), fr(r.auc_cv, 4), fr(r.auc_sd, 3), fr(r.duree, 0)]);
const finalL = SY.comparaison.map((r) => [r.modele, r.famille, fr(r.auc, 3), `[${fr(r.auc_lo, 3)} ; ${fr(r.auc_hi, 3)}]`, fr(r.auc_pond, 3), fr(r.exclusion), fr(r.inclusion)]);
const att = DL.attention.slice(0, 3).map((a) => a.var);
const LIBATT = { part_telephone: "la part des membres avec téléphone", hhsize: "la taille du ménage", region: "la région", milieu: "le milieu", cm_educ: "l'éducation du chef", tv: "la télévision", elec_ac: "l'électricité", cm_csp: "la catégorie socioprofessionnelle du chef", cm_branche: "la branche d'activité du chef", logem: "le statut d'occupation du logement", nb_enfants_15: "le nombre d'enfants", superf: "la superficie agricole", cm_age: "l'âge du chef", ratio_dependance: "le ratio de dépendance", cm_matrimonial: "le statut matrimonial du chef", cm_sexe: "le sexe du chef", frigo: "le réfrigérateur" };
C_.push(
  H2("4.8. Apprentissage profond et comparaison d'ensemble"),
  P(`La recherche d'hyperparamètres du MLP (${T("grille")} et ${F("dlgrille")}) montre qu'un dropout élevé (0,3) améliore systématiquement la généralisation. La meilleure configuration (${MB.largeur}-${MB.largeur}-${MB.largeur / 2}, dropout ${fr(MB.dropout, 1)}) atteint une AUC de ${fr(MB.auc_cv, 3)} en validation par grappes, avec ${ent(MB.parametres)} paramètres et ${fr(MB.epoques_moy, 0)} époques en moyenne avant l'arrêt précoce. Le FT-Transformer (${ent(FT.parametres)} paramètres) obtient ${fr(FT.auc_cv, 3)}, pour un temps de calcul total de ${fr(FT.duree / 60, 0)} minutes sur processeur. Les poids d'attention du jeton [CLS] (${F("attention")}) sont relativement diffus (au plus ${fr(100 * DL.attention[0].poids, 1)} % contre ${fr(100 / 45, 1)} % sous une attention uniforme) et privilégient ${LIBATT[att[0]] || att[0]}, ${LIBATT[att[1]] || att[1]} et ${LIBATT[att[2]] || att[2]}. Ce profil diffère des valeurs SHAP du gradient boosting, dominées par des variables numériques : l'attention décrit la manière dont le réseau combine l'information, non l'importance prédictive des variables, et ne doit pas être interprétée comme telle.`),
  legende("Tableau", "grille", "Recherche d'hyperparamètres du MLP à plongements (validation par grappes)"),
  tableau(["Largeur des couches", "Dropout", "AUC CV", "(é.-t. plis)", "Durée (s)"], grilleL, [2472, 1500, 1700, 1700, 1700], { gras: (i) => DL.mlp_grille[i].largeur === MB.largeur && DL.mlp_grille[i].dropout === MB.dropout }),
  source("Source : estimations de l'auteur (PyTorch, CPU)."),
  ...figure("dl_apprentissage_grille.png", "dlgrille", "Courbes d'apprentissage des réseaux (pli 1) et grille d'hyperparamètres du MLP", 600),
  ...figure("dl_attention.png", "attention", "Poids d'attention moyens du jeton [CLS] du FT-Transformer (15 premières variables)", 470),
  P(`Le ${T("final")} et la ${F("compic")} comparent les neuf approches sur des plis strictement identiques. L'ensemble LightGBM + MLP + FT-Transformer (${fr(ens3.auc, 3)} ; IC : ${fr(ens3.auc_lo, 3)}–${fr(ens3.auc_hi, 3)}) et LightGBM seul (${fr(lgbm.auc, 3)} ; IC : ${fr(lgbm.auc_lo, 3)}–${fr(lgbm.auc_hi, 3)}) arrivent en tête, devant l'ensemble LightGBM + XGBoost (${fr(ens2.auc, 3)}). L'écart entre LightGBM et la régression logistique est de ${fr(dif.moy, 3)} point d'AUC (IC à 95 % : ${fr(dif.lo, 3)} à ${fr(dif.hi, 3)}) : ${dif.lo > 0 ? "il est statistiquement positif mais faible en pratique" : "il n'est pas statistiquement significatif"}. Seuls, les réseaux profonds (${fr(mlp.auc, 3)} et ${fr(ftt.auc, 3)}) se situent au niveau des modèles linéaires ; combinés à LightGBM, ils apportent une information complémentaire, mais le gain (+${fr(ens3.auc - lgbm.auc, 3)}) reste très inférieur à l'incertitude d'échantillonnage. Les intervalles de confiance de la plupart des modèles se recoupent : le choix entre eux doit privilégier la simplicité, l'interprétabilité et le coût de mise en œuvre.`),
  legende("Tableau", "final", "Comparaison finale des modèles (validation par grappes, plis identiques)"),
  tableau(["Modèle", "Famille", "AUC", "IC à 95 %", "AUC pondérée", "Exclusion (%)", "Inclusion (%)"], finalL, [2672, 1300, 900, 1500, 1000, 850, 850], { taille: 15, italique: (i) => SY.comparaison[i].famille === "Réseau profond" }),
  source("Note : IC par bootstrap des grappes (500 réplications) ; erreurs de ciblage à couverture fixe (taux de pauvreté). Source : estimations de l'auteur."),
  ...figure("comparaison_modeles_ic.png", "compic", "AUC et intervalles de confiance à 95 % de l'ensemble des modèles", 520),
);

// ---- 5. Discussion
C_.push(H1("5. Discussion"),
  H2("5.1. Implications pour les politiques publiques"),
  P(`Premièrement, la pauvreté est concentrée dans le milieu rural et dans le nord, mais la carte préfectorale et la précision des estimations régionales invitent à combiner un ciblage géographique fin et un ciblage individuel. Deuxièmement, l'éducation, l'électrification et l'assainissement apparaissent comme des leviers structurels complémentaires des transferts monétaires, de même que les politiques démographiques. Troisièmement, à budget égal, les méthodes d'apprentissage automatique ne réduisent l'erreur d'exclusion que d'environ un point par rapport au PMT linéaire : l'élargissement de la couverture, l'adaptation des règles par milieu (l'exclusion urbaine étant très élevée) et l'enrichissement de l'information (données administratives, téléphonie, imagerie) offrent des gains bien supérieurs à la sophistication algorithmique.`),
  H2("5.2. Forces de l'étude"),
  P(`La crédibilité des résultats repose sur un ensemble de choix méthodologiques qui constituent les principales forces de l'étude. Chacun répond à un enjeu connu des analyses de pauvreté et de ciblage sur données d'enquête : précision des estimations, fuite d'information lors de la validation, représentativité, vulnérabilité aux comportements stratégiques, transférabilité, comparabilité des modèles, réglage des réseaux de neurones, dimension spatiale et endogénéité potentielle de certaines variables.`),
  legende("Tableau", "limites", "Forces méthodologiques de l'étude : enjeu, traitement appliqué et résultat obtenu"),
  tableau(["Enjeu méthodologique", "Traitement appliqué", "Résultat obtenu"], [
    ["Précision tenant compte du plan de sondage", "Linéarisation de Taylor (strates × grappes), bootstrap des grappes pour le Gini", `Effet de plan ≈ ${fr(tg.p0_deff, 1)} ; les différences entre régions intermédiaires sont identifiées comme non significatives`],
    ["Validation sans fuite d'information entre ménages voisins", "Validation croisée par grappes, plis identiques pour tous les modèles", `Performances mesurées sans biais d'optimisme (écart de 0,2 à 0,5 point d'AUC avec une validation aléatoire)`],
    ["Représentativité des indicateurs prédictifs", "AUC pondérée, modèle entraîné pondéré, erreurs de ciblage pondérées", "Conclusions stables, quelle que soit la pondération"],
    ["Résistance aux comportements stratégiques", "PMT robuste sans téléphone ni biens durables", `Pouvoir discriminant conservé, au prix de ${fr(dAUC, 1)} point d'AUC`],
    ["Transférabilité géographique et calibration", "Région laissée de côté, diagrammes de fiabilité", "Classement transférable entre régions ; besoin de recalibrer les probabilités clairement établi"],
    ["Comparabilité des modèles à budget égal", "Ciblage à couverture fixe et courbes de ciblage", "Comparaison directe des erreurs d'exclusion et d'inclusion"],
    ["Réglage des réseaux de neurones", "Grille d'hyperparamètres en validation croisée, FT-Transformer en CV, ensemble", "Positionnement fiable des réseaux ; gain marginal en ensemble"],
    ["Dimension spatiale", "Cartographie SIG régionale et préfectorale", "Hétérogénéité infrarégionale mise en évidence"],
    ["Endogénéité potentielle des chocs", "Spécification sans chocs, six modèles alternatifs", "Déterminants inchangés"],
  ], [2600, 3236, 3236], { taille: 15, gauche: [1, 2] }),
  source("Source : auteur."),
  H2("5.3. Limites de l'étude"),
  P(`L'étude comporte néanmoins des limites, qui ouvrent autant de pistes de recherche. Premièrement, l'analyse est transversale : les relations estimées sont des associations et non des effets causaux, en particulier pour l'accès aux infrastructures et pour les chocs, dont la déclaration dépend vraisemblablement du niveau de vie. Deuxièmement, les estimations préfectorales reposent sur de petits échantillons (de ${ent(Math.min(...PREF.map((p) => p.n)))} à ${ent(Math.max(...PREF.map((p) => p.n)))} ménages) ; elles gagneraient à être consolidées par des méthodes d'estimation sur petits domaines combinant l'enquête et le recensement. Troisièmement, les modèles entraînés avec une pondération des classes produisent des probabilités mal calibrées : une recalibration (régression isotonique ou de Platt) est indispensable avant tout usage pour estimer des taux de pauvreté locaux. Quatrièmement, les variables observables ne permettent pas de distinguer les pauvres urbains des non-pauvres, comme le montre l'erreur d'exclusion très élevée dans le Grand Lomé ; des sources complémentaires (données administratives, téléphonie, imagerie) seraient nécessaires. Enfin, les réseaux de neurones ont été estimés sur processeur avec un espace d'hyperparamètres restreint ; l'ampleur de l'écart avec les modèles d'arbres rend toutefois peu probable une inversion du classement.`),
);

// ---- 6. Conclusion
C_.push(H1("6. Conclusion"),
  P(`À partir de l'EHCVM 2021-2022, cet article a mesuré la pauvreté et les inégalités au Togo en tenant compte du plan de sondage, les a cartographiées, en a identifié les déterminants et a comparé sept méthodes de ciblage selon un protocole adapté à la structure en grappes des données. La pauvreté touche ${fr(tg.p0)} % de la population (IC : ${fr(tg.p0_lo)}–${fr(tg.p0_hi)} %), avec un net gradient rural-urbain et nord-sud et une forte hétérogénéité préfectorale. L'éducation, la démographie du ménage, l'accès aux infrastructures et l'équipement téléphonique en sont les déterminants les plus robustes.`),
  P(`LightGBM offre la meilleure capacité prédictive parmi les modèles individuels (AUC = ${fr(lgbm.auc, 3)}), mais son avantage sur les modèles linéaires est faible. Les réseaux profonds, y compris le FT-Transformer, ne font pas mieux seuls sur ces données tabulaires de taille moyenne, et leur combinaison avec LightGBM (AUC = ${fr(ens3.auc, 3)}) n'apporte qu'un gain marginal. À couverture fixe, près d'un pauvre sur quatre reste exclu quel que soit le modèle. L'amélioration du ciblage passe donc d'abord par l'information mobilisée, la couverture des programmes et des règles adaptées aux contextes urbain et rural. Les prolongements naturels sont l'estimation sur petits domaines, l'exploitation des vagues successives de l'EHCVM et l'évaluation d'impact des programmes ciblés.`),
);

// ---- Références
// Références vérifiées le 11 décembre 2026 auprès de Crossref (DOI), d'arXiv et des sites des éditeurs ;
// le détail de la vérification est enregistré dans references/verification_references.json.
const REFS = [
  ["Aiken, E., Bellue, S., Karlan, D., Udry, C. et Blumenstock, J. E. (2022). Machine learning and phone data can improve targeting of humanitarian aid. Nature, 603(7903), 864-870.", "https://doi.org/10.1038/s41586-022-04484-9"],
  ["Blumenstock, J., Cadamuro, G. et On, R. (2015). Predicting poverty and wealth from mobile phone metadata. Science, 350(6264), 1073-1076.", "https://doi.org/10.1126/science.aac4420"],
  ["Breiman, L. (2001). Random forests. Machine Learning, 45(1), 5-32.", "https://doi.org/10.1023/A:1010933404324"],
  ["Brown, C., Ravallion, M. et van de Walle, D. (2018). A poor means test? Econometric targeting in Africa. Journal of Development Economics, 134, 109-124.", "https://doi.org/10.1016/j.jdeveco.2018.05.004"],
  ["Cameron, A. C. et Miller, D. L. (2015). A practitioner's guide to cluster-robust inference. Journal of Human Resources, 50(2), 317-372.", "https://doi.org/10.3368/jhr.50.2.317"],
  ["Chen, T. et Guestrin, C. (2016). XGBoost: A scalable tree boosting system. Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining, 785-794.", "https://doi.org/10.1145/2939672.2939785"],
  ["Coady, D., Grosh, M. et Hoddinott, J. (2004). Targeting of Transfers in Developing Countries: Review of Lessons and Experience. Washington, DC : Banque mondiale.", "https://doi.org/10.1596/0-8213-5769-7"],
  ["Deaton, A. (1997). The Analysis of Household Surveys: A Microeconometric Approach to Development Policy. Baltimore : Johns Hopkins University Press pour la Banque mondiale.", "https://doi.org/10.1596/0-8018-5254-4"],
  ["Foster, J., Greer, J. et Thorbecke, E. (1984). A class of decomposable poverty measures. Econometrica, 52(3), 761-766.", "https://doi.org/10.2307/1913475"],
  ["Gorishniy, Y., Rubachev, I., Khrulkov, V. et Babenko, A. (2021). Revisiting deep learning models for tabular data. Advances in Neural Information Processing Systems, 34.", "https://proceedings.neurips.cc/paper/2021/hash/9d86d83f925f2149e9edb0ac3b49229c-Abstract.html"],
  ["Grinsztajn, L., Oyallon, E. et Varoquaux, G. (2022). Why do tree-based models still outperform deep learning on typical tabular data? Advances in Neural Information Processing Systems, 35 (Datasets and Benchmarks Track).", "https://proceedings.neurips.cc/paper_files/paper/2022/hash/0378c7692da36807bdec87ab043cdadc-Abstract-Datasets_and_Benchmarks.html"],
  ["Grosh, M. E. et Baker, J. L. (1995). Proxy Means Tests for Targeting Social Programs: Simulations and Speculation. LSMS Working Paper n° 118. Washington, DC : Banque mondiale.", "https://doi.org/10.1596/0-8213-3313-5"],
  ["Guo, C. et Berkhahn, F. (2016). Entity embeddings of categorical variables. arXiv:1604.06737.", "https://arxiv.org/abs/1604.06737"],
  ["INSEED (2022). Enquête harmonisée sur les conditions de vie des ménages (EHCVM) 2021-2022, Togo [données, réf. TGO_2021_EHCVM-2_v02_M]. Lomé : Institut national de la statistique et des études économiques et démographiques, avec la Commission de l'UEMOA et la Banque mondiale. Diffusion : Microdata Library de la Banque mondiale.", "https://microdata.worldbank.org/index.php/catalog/6279"],
  ["Jean, N., Burke, M., Xie, M., Davis, W. M., Lobell, D. B. et Ermon, S. (2016). Combining satellite imagery and machine learning to predict poverty. Science, 353(6301), 790-794.", "https://doi.org/10.1126/science.aaf7894"],
  ["Ke, G., Meng, Q., Finley, T., Wang, T., Chen, W., Ma, W., Ye, Q. et Liu, T.-Y. (2017). LightGBM: A highly efficient gradient boosting decision tree. Advances in Neural Information Processing Systems, 30.", "https://proceedings.neurips.cc/paper/2017/hash/6449f44a102fde848669bdd9eb6b76fa-Abstract.html"],
  ["Kish, L. (1965). Survey Sampling. New York : John Wiley & Sons (réédition Wiley Classics Library, 1995).", "https://www.wiley.com/en-us/Survey+Sampling-p-9780471109495"],
  ["Loshchilov, I. et Hutter, F. (2019). Decoupled weight decay regularization. International Conference on Learning Representations (ICLR 2019). arXiv:1711.05101.", "https://arxiv.org/abs/1711.05101"],
  ["Lundberg, S. M. et Lee, S.-I. (2017). A unified approach to interpreting model predictions. Advances in Neural Information Processing Systems, 30.", "https://proceedings.neurips.cc/paper/2017/hash/8a20a8621978632d76c43dfd28b67767-Abstract.html"],
  ["McBride, L. et Nichols, A. (2018). Retooling poverty targeting using out-of-sample validation and machine learning. World Bank Economic Review, 32(3), 531-550.", "https://doi.org/10.1093/wber/lhw056"],
  ["Paszke, A., Gross, S., Massa, F. et al. (2019). PyTorch: An imperative style, high-performance deep learning library. Advances in Neural Information Processing Systems, 32.", "https://proceedings.neurips.cc/paper/2019/hash/bdbca288fee7f92f2bfa9f7012727740-Abstract.html"],
  ["Pedregosa, F., Varoquaux, G., Gramfort, A. et al. (2011). Scikit-learn: Machine learning in Python. Journal of Machine Learning Research, 12, 2825-2830.", "https://jmlr.org/papers/v12/pedregosa11a.html"],
  ["Roberts, D. R., Bahn, V., Ciuti, S. et al. (2017). Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure. Ecography, 40(8), 913-929.", "https://doi.org/10.1111/ecog.02881"],
  ["Smith, L. N. et Topin, N. (2019). Super-convergence: Very fast training of neural networks using large learning rates. Proceedings of SPIE, vol. 11006, Artificial Intelligence and Machine Learning for Multi-Domain Operations Applications.", "https://doi.org/10.1117/12.2520589"],
  ["Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A. N., Kaiser, Ł. et Polosukhin, I. (2017). Attention is all you need. Advances in Neural Information Processing Systems, 30.", "https://proceedings.neurips.cc/paper/2017/hash/3f5ee243547dee91fbd053c1c4a845aa-Abstract.html"],
  ["Wolter, K. M. (2007). Introduction to Variance Estimation (2e éd.). New York : Springer, coll. Statistics for Social and Behavioral Sciences.", "https://doi.org/10.1007/978-0-387-35099-8"],
];
C_.push(H1("Références bibliographiques"),
  P([{ t: "Toutes les références ont été vérifiées auprès de Crossref, d'arXiv ou du site de l'éditeur ; les liens ont été consultés le 11 décembre 2026.", i: true }], { run: { size: 18 }, spacing: { after: 160 } }),
  ...REFS.map(([t, url]) => new Paragraph({ alignment: AlignmentType.LEFT, indent: { left: 567, hanging: 567 }, spacing: { after: 80 },
    children: [new TextRun({ text: t + " ", size: 19, font: FONT }),
      new ExternalHyperlink({ link: url, children: [new TextRun({ text: url, size: 17, font: FONT, color: "1F4E9E", underline: {} })] })] })));

// ---- Annexes
const hp = MA.lgbm_best;
const titreCase = (s) => s.toLowerCase().replace(/(^|[\s-])(\p{L})/gu, (_, a, b) => a + b.toUpperCase());
const prefL = [...PREF].sort((a, b) => b.p0 - a.p0).map((p) => [titreCase(p.unite), fr(p.p0), ent(p.n), p.n < 60 ? "Oui" : "Non"]);
const plisL = [0, 1, 2, 3, 4].map((k) => { const a = DL.plis.mlp[k], b = DL.plis.ftt[k]; return [`Pli ${k + 1}`, fr(a.auc_test, 3), String(a.epoques), fr(a.duree, 0), fr(b.auc_test, 3), String(b.epoques), fr(b.duree, 0)]; });
C_.push(H1("Annexes"),
  H2("Annexe A. Hyperparamètres des modèles"),
  legende("Tableau", "hp", "Hyperparamètres retenus"),
  tableau(["Modèle", "Hyperparamètres"], [
    ["PMT classique", "Régression linéaire (MCO) du logarithme de la consommation sur les 45 variables (indicatrices et variables standardisées)"],
    ["Régression logistique", "Pénalité L2, C = 0,5, pondération équilibrée des classes"],
    ["Forêt aléatoire", "400 arbres, 3 observations minimum par feuille, pondération équilibrée des classes"],
    ["XGBoost", "400 arbres, taux 0,05, profondeur 4, sous-échantillonnage 0,8 (lignes et colonnes), scale_pos_weight = ratio des classes"],
    ["LightGBM optimisé", `${hp.n_estimators} arbres, taux ${fr(hp.learning_rate, 2)}, ${hp.num_leaves} feuilles, ${hp.min_child_samples} obs. min. par feuille, λ = ${hp.reg_lambda}, colonnes ${fr(hp.colsample_bytree, 1)}, lignes ${fr(hp.subsample, 2)} (25 combinaisons, CV par grappes)`],
    ["MLP + plongements", `Plongements min(16, (k+1)/2), couches ${MB.largeur}-${MB.largeur}-${MB.largeur / 2}, BatchNorm, SiLU, dropout ${fr(MB.dropout, 1)}, AdamW (taux max 3·10⁻³), one-cycle, 80 époques max, patience 12`],
    ["FT-Transformer", "Jetons de dimension 32, 2 couches, 4 têtes, FFN 64, dropout 0,15, pré-normalisation, jeton [CLS], AdamW (taux max 10⁻³), 50 époques max, patience 10"],
  ], [2272, 6800], { taille: 16, gauche: [1] }),
  source("Source : auteur."),
  H2("Annexe B. Pauvreté par préfecture"),
  legende("Tableau", "pref", "Incidence de la pauvreté par unité préfectorale (estimations indicatives)"),
  tableau(["Préfecture", "P0 (%)", "Ménages", "< 60 ménages"], prefL, [3672, 1800, 1800, 1800], { taille: 15, coupable: true }),
  source("Note : unités appariées au fond RGPH4 (Grand Lomé = Lomé commune et Golfe). Source : EHCVM 2021-2022, calculs de l'auteur."),
  H2("Annexe C. Réseaux de neurones : résultats par pli"),
  legende("Tableau", "plis", "AUC, nombre d'époques et durée d'entraînement par pli (validation par grappes)"),
  tableau(["Pli", "MLP : AUC", "MLP : époques", "MLP : durée (s)", "FT-T. : AUC", "FT-T. : époques", "FT-T. : durée (s)"], plisL, [1272, 1300, 1300, 1300, 1300, 1300, 1300]),
  source("Source : estimations de l'auteur (PyTorch, CPU)."),
);
if (iT !== ORDRE_T.length || iF !== ORDRE_F.length) throw new Error(`Numérotation incomplète : ${iT}/${ORDRE_T.length} tableaux, ${iF}/${ORDRE_F.length} figures`);

// ------------------------------------------------------------------ document
const entete = () => ({ default: new Header({ children: [new Paragraph({ alignment: AlignmentType.RIGHT, border: { bottom: { style: BorderStyle.SINGLE, size: 4, color: "999999", space: 4 } },
  children: [new TextRun({ text: "Pauvreté, inégalités et ciblage des ménages au Togo – EHCVM 2021-2022", italics: true, size: 16, color: "555555", font: FONT })] })] }) });
const pied = () => ({ default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ children: [PageNumber.CURRENT], size: 18, font: FONT })] })] }) });
const PORTRAIT = { page: { size: { width: 11906, height: 16838 }, margin: { top: 1417, bottom: 1417, left: 1417, right: 1417 } } };
const PAYSAGE = { page: { size: { width: 11906, height: 16838, orientation: PageOrientation.LANDSCAPE }, margin: { top: 1000, bottom: 1000, left: 1417, right: 1417 } } };
function decouperSections(elements) {
  const sections = []; let courant = [];
  const fermer = () => { if (courant.length) sections.push({ properties: PORTRAIT, headers: entete(), footers: pied(), children: courant }); courant = []; };
  for (const e of elements) {
    if (e && e.__paysage) { fermer(); sections.push({ properties: PAYSAGE, headers: entete(), footers: pied(), children: e.__paysage.flat(Infinity) }); }
    else courant.push(e);
  }
  fermer();
  return sections;
}
const doc = new Document({
  creator: "Auteur", title: TITRE, description: "Article scientifique – EHCVM 2021-2022 Togo (version 3)",
  styles: {
    default: { document: { run: { font: FONT, size: 22 }, paragraph: { spacing: { after: 120, line: 288 } } } },
    paragraphStyles: [
      { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true, run: { font: FONT, size: 28, bold: true, color: "1F3864" }, paragraph: { spacing: { before: 0, after: 200 }, keepNext: true, pageBreakBefore: true, outlineLevel: 0 } },
      { id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true, run: { font: FONT, size: 24, bold: true, color: "2E5496" }, paragraph: { spacing: { before: 240, after: 120 }, keepNext: true, outlineLevel: 1 } },
      { id: "Heading3", name: "Heading 3", basedOn: "Normal", next: "Normal", quickFormat: true, run: { font: FONT, size: 22, bold: true, italics: true, color: "1F3864" }, paragraph: { spacing: { before: 200, after: 100 }, keepNext: true, outlineLevel: 2 } },
    ],
  },
  footnotes: { 1: { children: [new Paragraph({ children: [new TextRun({ text: "Les statistiques de pauvreté sont calculées au niveau individuel : chaque ménage est pondéré par le produit de son poids de sondage (hhweight) et de sa taille (hhsize).", size: 17, font: FONT })] })] } },
  sections: decouperSections(C_.flat(Infinity)),
});
const sortie = path.join(ICI, "Article_Pauvrete_Ciblage_Togo_EHCVM2021-2022_v3.docx");
Packer.toBuffer(doc).then((b) => { fs.writeFileSync(sortie, b); console.log("Écrit :", sortie, `(${iT} tableaux, ${iF} figures dont 9 cartes, ${nE} équations)`); });






