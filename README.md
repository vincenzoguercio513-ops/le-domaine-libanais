# Le Domaine Libanais — site vitrine

Site statique (HTML / CSS / JS sans dépendance, palette « terre cuite » par défaut, version vert sauge via `?theme=sauge`) du restaurant & traiteur libanais **Le Domaine Libanais**, 13 rue du Rocher, 94440 Santeny.

## Pages

- `index.html` : accueil (la maison, plats signatures, formules, traiteur, horaires, livraison, accès)
- `carte.html` : la carte complète illustrée, navigation par rubrique, filtre végétarien, carte PDF téléchargeable
- `credits.html` : crédits et licences des photos

## Modifier la carte

Les plats et les prix sont dans `tools/menu_data.py`. Après modification :

```bash
python tools/build.py
```

Le script régénère `index.html`, `carte.html` et `credits.html`. Commitez les fichiers générés : Render sert le dépôt tel quel, sans étape de build.

## Déploiement

Render, en **Static Site** gratuit (voir `render.yaml`) :

- Build command : aucune
- Publish directory : `.`
- Chaque `git push` sur `main` redéploie automatiquement.

## Aperçu local

```bash
python -m http.server 8000
```

Puis ouvrir http://localhost:8000.

## Crédits

Photos de la salle et du mouhallabieh : Le Domaine Libanais. Photos d'illustration des plats : Wikimedia Commons, sous licences libres (détail dans `credits.html`). Icônes : Lucide (ISC). Polices : Cormorant Garamond et Karla (Google Fonts, OFL).
