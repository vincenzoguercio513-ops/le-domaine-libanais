---
version: alpha
name: Le Domaine Libanais
description: Site du restaurant et traiteur libanais de Santeny, pour les habitants du coin qui veulent voir les plats, les prix et appeler ; il doit donner l'impression d'entrer dans la salle, claire et généreuse.
colors:
  ground: "#f7f1e6"       # crème, fond principal (choix du client)
  sable: "#efe4d2"        # encadrés et cartes sur crème
  grenade: "#a3243b"      # boutons et prix (choix du client)
  lait: "#f5f8f6"         # sections alternées
  menthe: "#d7ece7"       # murs vert d'eau, vitrine
  sarcelle: "#2a7c6f"     # couleur de l'ancien site : actions
  sarcelle-fonce: "#1c534a"
  ink: "#10302b"
  muted: "#4d625d"
  sauge: "#8a9a83"        # logo, suspensions, végétarien
  citron: "#e2d229"       # étiquettes de prix (citronnade de Batroun)
  ligne: "#d3e2dd"
typography:
  display:
    fontFamily: Rakkas
    fontSize: clamp(2.6rem, 5.2vw, 4.6rem)
    fontWeight: 500
    letterSpacing: -0.015em
  body:
    fontFamily: Jost
    fontSize: 1.0625rem
    lineHeight: 1.6
  logo:
    fontFamily: Cormorant Garamond
    note: logo et tous les titres ; Jost pour le texte, les boutons et le nom dans l'en-tête
rounded:
  tag: 4px
  photo: 14px
  vitrine: 28px
  button: 999px
spacing:
  sm: 12px
  md: 24px
  lg: clamp(68px, 8vw, 112px)
components:
  button-primary:
    backgroundColor: "{colors.grenade}"
    textColor: "{colors.ground}"
    rounded: "{rounded.button}"
    padding: 12px 24px
  price-tag:
    backgroundColor: "{colors.grenade}"
    textColor: "{colors.ground}"
    rounded: "{rounded.tag}"
---

## Overview

Restaurant et traiteur libanais familial, ouvert en 2021 dans le centre commercial du Domaine à Santeny ; ses visiteurs sont surtout des voisins sur téléphone qui veulent un plat, un prix et un numéro. Le site reprend la salle elle-même : murs blancs et vert d'eau, suspensions sauge, bordure de carreaux de ciment au sol, vitrine réfrigérée de mezzes au centre, et le vert sarcelle de leur ancien site.

L'idée structurante : **la vitrine**. Les plats sont posés sur des plateaux avec une étiquette de prix, comme derrière la vitre du comptoir, sur un socle en carreaux de ciment.

## Colors

- **Ground (#ffffff)** : les murs blancs de la salle.
- **Menthe (#d7ece7)** : les murs vert d'eau ; fond de la vitrine et des encadrés.
- **Sarcelle (#2a7c6f)** : un seul rôle, l'action (boutons, liens actifs). 4,9:1 avec le blanc.
- **Ink (#10302b)** : texte, plus de 13:1 sur blanc. **Muted (#4d625d)** : texte secondaire, environ 6,3:1.
- **Jaune (#e2d229)** : repris de l'huile d'olive sur la photo de l'accueil ; étiquette de l'accueil et étoiles. Texte ink dessus.
- **Sauge (#8a9a83)** : logo et repère végétarien uniquement.

## Typography

Jost partout (proche de la Brandon Grotesque de leur ancienne charte), deux graisses : 400 pour le texte, 500 pour les titres et prix. Le titre d'accueil est le seul endroit où le texte devient grand (jusqu'à 4,6rem). Cormorant Garamond reste réservée au nom dans le logo, qui ne change pas.

## Layout

Conteneur de 1200px. Accueil : texte à gauche, vitrine à droite ; puis index de la carte, Batroun, la salle, formules en ardoise, traiteur, horaires et accès. Sur téléphone, la vitrine et les photos de la carte défilent à l'horizontale et une barre fixe « Appeler / La carte » reste en bas.

## Elevation & Depth

Tout est à plat : aucune ombre portée. Le survol se marque par un contour sarcelle, jamais par un soulèvement.

## Shapes

Étiquettes de prix 4px, photos et plateaux 14px, vitrine 28px en haut, boutons en pilule. Le motif de carreaux de ciment (`assets/img/tile.svg`) sert de socle à la vitrine et de bordure sous l'en-tête de la carte.

## Components

- **Plateau** : photo 4:3, nom, étiquette de prix citron.
- **Index de la carte** : une ligne par rubrique, nombre de choix, « dès X € » en étiquette.
- **Ardoise** : formules en lignes, prix à droite.
- **Plan** : jamais chargé sans accord (OpenStreetMap après clic).

## Do's and Don'ts

**Ne pas changer** : le logo (feuille sauge et nom en Cormorant), les prix et la carte (source : `tools/menu_data.py`).

**Choix du client (décembre 2026)** : fond crème, rouge grenade pour les boutons et les prix, titres en Rakkas (lettres latines au dessin oriental ; Cormorant pour le logo et les noms de plats), vert foncé pour le texte et les grands panneaux. Le jaune citron reste pour les étoiles et la pastille de l'accueil.

**Défauts refusés, à ne pas réintroduire** : palette d'une seule teinte, sur-titres en capitales espacées, mot du titre mis en couleur, tirets cadratins, rangées de cartes identiques, étapes « 1-2-3 », traits de couleur sur le côté ou en haut des encadrés, cartes qui se soulèvent au survol, point de statut qui pulse, pied de page en quatre colonnes, flèches collées aux boutons, apparition en fondu sur chaque bloc.
