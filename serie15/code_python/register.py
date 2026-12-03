import json, numpy as np
# Registre des risques de l'exploitation (évaluation experte indicative, FCFA par an, exploitation de 10 ha)
# (risque, catégorie, étape de la chaîne, probabilité annuelle, impact si survenue en FCFA, atténuation)
REG=[
 ("Sécheresse (poches en cours de cycle)","Climatiques","Production",0.30,2400000,"Variétés précoces tolérantes, assurance indicielle"),
 ("Inondation","Climatiques","Production",0.08,1200000,"Billonnage, choix des parcelles"),
 ("Variabilité des pluies (semis tardif)","Climatiques","Production",0.45,600000,"Calendrier agro-climatique, mécanisation du semis"),
 ("Vagues de chaleur","Climatiques","Production",0.15,500000,"Dates de semis adaptées"),
 ("Vents violents (verse du maïs)","Climatiques","Récolte",0.10,400000,"Variétés à tige robuste"),
 ("Érosion","Climatiques","Production",0.25,300000,"Courbes de niveau, couverture du sol"),
 ("Chenille légionnaire d'automne","Biologiques","Production",0.40,900000,"Lutte intégrée, surveillance"),
 ("Rouille du soja","Biologiques","Production",0.20,500000,"Variétés tolérantes, rotation"),
 ("Ravageurs des stocks","Biologiques","Stockage",0.35,450000,"Sacs hermétiques, magasin"),
 ("Invasion acridienne","Biologiques","Production",0.02,2000000,"Alerte précoce"),
 ("Maladies du petit bétail","Biologiques","Production",0.10,300000,"Vaccination"),
 ("Mauvaises pratiques culturales","Techniques","Production",0.30,500000,"Conseil agricole, formation"),
 ("Panne du motoculteur","Techniques","Production",0.25,400000,"Entretien préventif, pièces"),
 ("Défaillance énergétique (séchage)","Techniques","Post-récolte",0.15,100000,"Séchage solaire"),
 ("Hausse du prix des engrais","Économiques","Approvisionnement",0.35,600000,"Achats groupés, fumure organique"),
 ("Chute du prix du maïs à la récolte","Économiques","Commercialisation",0.40,700000,"Warrantage, vente différée"),
 ("Inflation","Économiques","Approvisionnement",0.50,200000,"Indexation des contrats"),
 ("Récession économique","Économiques","Consommation",0.10,500000,"Diversification des débouchés"),
 ("Défaut de remboursement du crédit","Financiers","Commercialisation",0.12,800000,"Échéancier adapté, assurance"),
 ("Manque de liquidité à la soudure","Financiers","Approvisionnement",0.30,400000,"Épargne, warrantage"),
 ("Hausse des taux d'intérêt","Financiers","Approvisionnement",0.15,150000,"Crédit à taux fixe"),
 ("Surendettement","Financiers","Approvisionnement",0.08,1000000,"Plan de financement prudent"),
 ("Suppression de la subvention engrais","Institutionnels","Approvisionnement",0.15,900000,"Fumure organique, achats groupés"),
 ("Restrictions d'exportation","Institutionnels","Distribution",0.15,600000,"Marchés locaux, transformation"),
 ("Changement fiscal","Institutionnels","Commercialisation",0.10,100000,"Veille réglementaire"),
 ("Dégradation des pistes","Logistiques","Transport",0.50,300000,"Groupage, entretien communautaire"),
 ("Retards de transport","Logistiques","Transport",0.30,150000,"Contrats de transport"),
 ("Insuffisance de stockage (pertes)","Logistiques","Post-récolte",0.25,350000,"Magasin, séchage, PICS"),
 ("Coupures d'énergie","Logistiques","Transformation",0.20,50000,"Groupe de secours"),
 ("Volatilité des marchés","Commerciaux","Commercialisation",0.45,500000,"Contrats, stockage"),
 ("Rupture de contrat (acheteur soja)","Commerciaux","Distribution",0.15,700000,"Plusieurs acheteurs, coopérative"),
 ("Concurrence (importations)","Commerciaux","Distribution",0.30,200000,"Qualité, label"),
 ("Variabilité de la demande","Commerciaux","Consommation",0.25,300000,"Transformation locale"),
 ("Conflit foncier","Sociaux","Production",0.05,1500000,"Sécurisation foncière"),
 ("Pénurie de main-d'œuvre","Sociaux","Récolte",0.30,350000,"Mécanisation, entraide"),
 ("Exode rural des jeunes","Sociaux","Production",0.20,200000,"Emplois, revenus attractifs"),
 ("Instabilité sociale","Sociaux","Distribution",0.05,500000,"Organisation des producteurs"),
 ("Dégradation des sols","Environnementaux","Production",0.40,400000,"Rotation avec soja, fumure organique"),
 ("Pollution (pesticides)","Environnementaux","Production",0.15,200000,"Lutte intégrée"),
 ("Déforestation (pression foncière)","Environnementaux","Production",0.10,100000,"Agroforesterie"),
 ("Stress hydrique","Environnementaux","Production",0.30,500000,"Paillage, zaï"),
 ("Pertes à la transformation","Techniques","Transformation",0.15,150000,"Équipements adaptés"),
]
CATS=["Climatiques","Biologiques","Techniques","Économiques","Financiers","Institutionnels","Logistiques","Commerciaux","Sociaux","Environnementaux"]
STAGES=["Approvisionnement","Production","Récolte","Post-récolte","Stockage","Transformation","Transport","Distribution","Commercialisation","Consommation"]
PCT={'Sécheresse (poches en cours de cycle)': (0.25, 30), 'Inondation': (0.08, 15), 'Variabilité des pluies (semis tardif)': (0.45, 5), 'Vagues de chaleur': (0.15, 4), 'Vents violents (verse du maïs)': (0.1, 3), 'Érosion': (0.25, 2), "Chenille légionnaire d'automne": (0.4, 12), 'Rouille du soja': (0.2, 5), 'Ravageurs des stocks': (0.35, 4), 'Invasion acridienne': (0.02, 30), 'Maladies du petit bétail': (0.1, 3), 'Mauvaises pratiques culturales': (0.3, 5), 'Panne du motoculteur': (0.25, 4), 'Défaillance énergétique (séchage)': (0.15, 1), 'Hausse du prix des engrais': (0.35, 7), 'Chute du prix du maïs à la récolte': (0.4, 12), 'Inflation': (0.5, 2), 'Récession économique': (0.1, 6), 'Défaut de remboursement du crédit': (0.12, 10), 'Manque de liquidité à la soudure': (0.3, 4), "Hausse des taux d'intérêt": (0.15, 1.5), 'Surendettement': (0.08, 15), 'Suppression de la subvention engrais': (0.15, 10), "Restrictions d'exportation": (0.15, 8), 'Changement fiscal': (0.1, 1), 'Dégradation des pistes': (0.5, 3), 'Retards de transport': (0.3, 1.5), 'Insuffisance de stockage (pertes)': (0.25, 5), "Coupures d'énergie": (0.2, 0.5), 'Volatilité des marchés': (0.45, 6), 'Rupture de contrat (acheteur soja)': (0.15, 11), 'Concurrence (importations)': (0.3, 2), 'Variabilité de la demande': (0.25, 3), 'Conflit foncier': (0.05, 25), "Pénurie de main-d'œuvre": (0.3, 4), 'Exode rural des jeunes': (0.2, 2), 'Instabilité sociale': (0.05, 6), 'Dégradation des sols': (0.4, 4), 'Pollution (pesticides)': (0.15, 2), 'Déforestation (pression foncière)': (0.1, 1), 'Stress hydrique': (0.3, 5), 'Pertes à la transformation': (0.15, 1.5)}
MITIG={"Climatiques":0.30,"Biologiques":0.40,"Techniques":0.50,"Économiques":0.35,"Financiers":0.40,"Institutionnels":0.10,"Logistiques":0.45,
       "Commerciaux":0.45,"Sociaux":0.20,"Environnementaux":0.30}
def pclass(p): return 1 if p<0.05 else 2 if p<0.15 else 3 if p<0.30 else 4 if p<0.45 else 5
def iclass(x): q=100*x/6389000.0; return 1 if q<1 else 2 if q<2.5 else 3 if q<5 else 4 if q<12.5 else 5
PB=6389000.0
rows=[]
for n,c,s,p,i,m in REG:
    p,q=PCT[n]; i=PB*q/200
    rows.append(dict(risk=n,cat=c,stage=s,p=p,impact=i,el=p*i,pc=pclass(p),ic=iclass(i),crit=pclass(p)*iclass(i),mit=m))
EL=sum(r['el'] for r in rows)
cat_el={c:sum(r['el'] for r in rows if r['cat']==c) for c in CATS}
cat_el_B={c:cat_el[c]*(1-MITIG[c]) for c in CATS}
stage={}
for s in STAGES:
    rs=[r for r in rows if r['stage']==s]
    top=max(rs,key=lambda r:r['crit']*1e9+r['el'])
    stage[s]=dict(n=len(rs),el=sum(r['el'] for r in rs),top=top['risk'],p=top['p'],impact=top['impact'],crit=top['crit'],mit=top['mit'])
flows={(c,s):sum(r['el'] for r in rows if r['cat']==c and r['stage']==s) for c in CATS for s in STAGES}
HEAT=["Sécheresse (poches en cours de cycle)","Chute du prix du maïs à la récolte","Chenille légionnaire d'automne","Défaut de remboursement du crédit",
      "Insuffisance de stockage (pertes)","Maladies du petit bétail","Rupture de contrat (acheteur soja)","Hausse du prix des engrais"]
out=dict(PB=PB,rows=rows,EL=EL,EL_B=sum(cat_el_B.values()),cat_el=cat_el,cat_el_B=cat_el_B,stage=stage,flows={f"{a}|{b}":v for (a,b),v in flows.items() if v>0},
         cats=CATS,stages=STAGES,heat=[r for r in rows if r['risk'] in HEAT],mitig=MITIG)
json.dump(out,open('reg15.json','w'),indent=1,ensure_ascii=False)
print('EL',round(EL),'EL_B',round(out['EL_B']))
print({c:round(v) for c,v in cat_el.items()})
for s,v in stage.items(): print(s,v['n'],round(v['el']),v['top'],v['crit'])
