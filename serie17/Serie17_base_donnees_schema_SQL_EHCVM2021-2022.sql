-- Schéma de la base relationnelle SQLite EHCVM 2021-2022 (Togo) : 6 tables et 2 vues
-- Les microdonnées ne sont pas redistribuées : à obtenir auprès de la Microdata Library
-- de la Banque mondiale (catalogue 6279, réf. TGO_2021_EHCVM-2_v02_M) puis charger avec le programme 01.

DROP VIEW  IF EXISTS v_menages_complet;
DROP VIEW  IF EXISTS v_composition_menage;
DROP TABLE IF EXISTS individus;
DROP TABLE IF EXISTS logement_actifs;
DROP TABLE IF EXISTS bien_etre;
DROP TABLE IF EXISTS menages;
DROP TABLE IF EXISTS grappes;
DROP TABLE IF EXISTS regions;

CREATE TABLE regions (
    region_id INTEGER PRIMARY KEY,
    nom       TEXT NOT NULL UNIQUE
);
CREATE TABLE grappes (
    grappe_id INTEGER PRIMARY KEY,
    region_id INTEGER NOT NULL REFERENCES regions(region_id),
    milieu    TEXT
);
CREATE TABLE menages (
    hhid INTEGER PRIMARY KEY,
    grappe_id INTEGER NOT NULL REFERENCES grappes(grappe_id),
    hhweight REAL, hhsize INTEGER,
    cm_sexe TEXT, cm_age REAL, cm_educ TEXT, cm_csp TEXT, cm_branche TEXT,
    cm_matrimonial TEXT, cm_alphabetise TEXT
);
CREATE TABLE bien_etre (
    hhid INTEGER PRIMARY KEY REFERENCES menages(hhid),
    conso_alim REAL, conso_non_alim REAL, conso_totale REAL,
    pcexp REAL, zref REAL, pauvre INTEGER CHECK (pauvre IN (0, 1))
);
CREATE TABLE logement_actifs (
    hhid INTEGER PRIMARY KEY REFERENCES menages(hhid),
    logem TEXT,
    elec_ac REAL, elec_ur REAL, elec_ua REAL, eauboi_ss REAL, eauboi_sp REAL, toilet REAL,
    eva_toi REAL, eva_eau REAL, ordure REAL, sol REAL, mur REAL, toit REAL,
    tv REAL, frigo REAL, ordin REAL, car REAL, cuisin REAL, decod REAL, fer REAL,
    superf REAL, grosrum REAL, petitrum REAL, porc REAL, volail REAL, lapin REAL,
    sh_co_natu REAL, sh_co_eco REAL, sh_co_vio REAL, sh_co_oth REAL, sh_id_demo REAL, sh_id_eco REAL
);
CREATE TABLE individus (
    hhid INTEGER NOT NULL REFERENCES menages(hhid),
    membre_id INTEGER NOT NULL,
    sexe TEXT, age REAL, lien_cm TEXT, religion TEXT, a_telephone INTEGER,
    PRIMARY KEY (hhid, membre_id)
);
CREATE INDEX idx_menages_grappe ON menages(grappe_id);
CREATE INDEX idx_individus_hhid ON individus(hhid);


CREATE VIEW v_composition_menage AS
SELECT hhid,
       COUNT(*)                                        AS nb_membres,
       SUM(CASE WHEN age < 15  THEN 1 ELSE 0 END)      AS nb_enfants_15,
       SUM(CASE WHEN age >= 65 THEN 1 ELSE 0 END)      AS nb_ages_65,
       AVG(a_telephone)                                AS part_telephone,
       1.0 * SUM(CASE WHEN age < 15 OR age >= 65 THEN 1 ELSE 0 END)
           / MAX(SUM(CASE WHEN age BETWEEN 15 AND 64 THEN 1 ELSE 0 END), 1) AS ratio_dependance
FROM individus
GROUP BY hhid;

CREATE VIEW v_menages_complet AS
SELECT m.*, r.nom AS region, g.milieu,
       b.conso_alim, b.conso_non_alim, b.conso_totale, b.pcexp, b.zref, b.pauvre,
       m.hhweight * m.hhsize AS poids_indiv,
       l.logem, l.elec_ac, l.elec_ur, l.elec_ua, l.eauboi_ss, l.eauboi_sp, l.toilet, l.eva_toi, l.eva_eau,
       l.ordure, l.sol, l.mur, l.toit, l.tv, l.frigo, l.ordin, l.car, l.cuisin, l.decod, l.fer,
       l.superf, l.grosrum, l.petitrum, l.porc, l.volail, l.lapin,
       l.sh_co_natu, l.sh_co_eco, l.sh_co_vio, l.sh_co_oth, l.sh_id_demo, l.sh_id_eco,
       c.nb_membres, c.nb_enfants_15, c.nb_ages_65, c.part_telephone, c.ratio_dependance
FROM menages m
JOIN grappes g          ON g.grappe_id = m.grappe_id
JOIN regions r          ON r.region_id = g.region_id
JOIN bien_etre b        ON b.hhid = m.hhid
JOIN logement_actifs l  ON l.hhid = m.hhid
LEFT JOIN v_composition_menage c ON c.hhid = m.hhid;
