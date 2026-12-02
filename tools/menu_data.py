# -*- coding: utf-8 -*-
"""Données de la carte — Le Domaine Libanais (source : carte PDF officielle).

Chaque plat : (nom, description, prix, options)
options : veg=True (végétarien), qty="2 pièces", img="nom-image" (assets/img/plats/<img>.webp)
"""

def d(name, desc, price, **kw):
    return {"name": name, "desc": desc, "price": price, **kw}


SECTIONS = [
    {
        "id": "mezzes-froides",
        "title": "Mezzes froides",
        "intro": "Le cœur de la table libanaise : à partager, à picorer, à recommencer.",
        "featured": [("Hommos", "houmous"), ("Taboulé", "taboule"), ("Moutabal batenjen", "moutabal")],
        "items": [
            d("Taboulé", "Salade de persil, tomate, blé concassé, oignon, jus de citron, huile d'olive", "6", veg=True, img="taboule"),
            d("Salade orientale", "Tomate, concombre, oignon, menthe séchée, jus de citron, huile d'olive", "6", veg=True, img="salade-orientale"),
            d("Feuilles de vigne", "Feuilles de vigne farcies au riz et aux herbes", "6", veg=True, qty="7 pièces", img="feuilles-de-vigne"),
            d("Purée d'ail", "Crème d'ail, jus de citron, huile de tournesol", "6", veg=True),
            d("Hommos", "Purée de pois chiche, crème de sésame, jus de citron", "6,5", veg=True, img="houmous"),
            d("Hommos beyrouthi", "Purée de pois chiche, crème de sésame, jus de citron, oignon, persil, paprika", "6,5", veg=True),
            d("Moutabal batenjen", "Caviar d'aubergine, crème de sésame, jus de citron", "6,5", veg=True, img="moutabal"),
            d("Moutabal koussa", "Caviar de courgette, crème de sésame, jus de citron", "6,5", veg=True),
            d("Moussakaa", "Aubergine, pois chiche, oignon, piment, sauce tomate", "6,5", veg=True),
            d("Moujadara", "Purée de lentilles, riz, oignon caramélisé", "6,5", veg=True, img="moujadara"),
            d("Loubieh", "Haricots verts, oignon, sauce tomate", "6,5", veg=True),
            d("Yaourt concombre", "Yaourt, concombre, ail, menthe séchée", "6,5", veg=True),
            d("Kabis", "Assortiment de légumes marinés", "2,5", veg=True),
        ],
    },
    {
        "id": "mezzes-chaudes",
        "title": "Mezzes chaudes",
        "intro": "Croustillants, dorés, servis par deux — à commander par paires.",
        "featured": [("Kébbé boulette", "kebbe"), ("Falafel", "falafel"), ("Fatayer", "fatayer")],
        "items": [
            d("Kébbé boulette", "Boulette de boulgour farcie au bœuf, oignon, pignons", "4,5", qty="2 pièces", img="kebbe"),
            d("Safiha", "Rissole de bœuf ouverte, tomate, oignon", "4", qty="2 pièces"),
            d("Samboussek viande", "Rissole de bœuf, oignon, pignons", "4", qty="2 pièces", img="sambousek"),
            d("Samboussek fromage", "Rissole de fromage, oignon, menthe séchée", "4", veg=True, qty="2 pièces"),
            d("Rikakat", "Feuilleté au fromage, oignon, menthe séchée", "4", veg=True, qty="2 pièces"),
            d("Fatayer", "Chausson aux épinards citronnés, oignon, sumac", "4", veg=True, qty="2 pièces", img="fatayer"),
            d("Falafel", "Boulette de fève et de pois chiche, oignon, coriandre, ail", "4", veg=True, qty="2 pièces", img="falafel"),
        ],
    },
    {
        "id": "a-cotes",
        "title": "Les à-côtés",
        "intro": None,
        "items": [
            d("Batata harra", "Pommes de terre sautées, coriandre, ail, concentré de tomate pimenté", "5", veg=True),
            d("Boulgour aux tomates", "Boulgour, tomate, oignon, huile d'olive", "4,5", veg=True),
            d("Riz vermicelles", "", "4,5", veg=True),
            d("Pommes de terre rondelles", "", "4,5", veg=True),
        ],
    },
    {
        "id": "sandwichs",
        "title": "Sandwichs",
        "intro": "Roulés dans le pain libanais, servis avec pommes de terre rondelles.",
        "items": [
            d("Agneau", "Brochette d'agneau mariné, hommos, oignon, tomate, pommes de terre rondelles", "8,5"),
            d("Soujouk", "Saucisses de bœuf épicées, purée d'ail, tomate, cornichon, pommes de terre rondelles", "8,5"),
            d("Chawarma bœuf", "Émincé de bœuf au four, crème de sésame, tomate, oignon, persil, pommes de terre rondelles", "8"),
            d("Chawarma poulet", "Émincé de poulet rôti à la broche, purée d'ail, salade, cornichon, pommes de terre rondelles", "7,5"),
            d("Kafta", "Brochette de bœuf haché, hommos, tomate, oignon, persil, pommes de terre rondelles", "7,5"),
            d("Taouk", "Brochette de blanc de poulet, purée d'ail, salade, cornichon, pommes de terre rondelles", "7,5"),
            d("Foie de volaille", "Foie de volaille, purée d'ail, salade, cornichon, pommes de terre rondelles", "7,5"),
            d("Falafel", "Falafel, crème de sésame, salade, tomate, persil, menthe, cornichon", "7", veg=True),
        ],
    },
    {
        "id": "plats",
        "title": "Les assiettes",
        "intro": "Les assiettes marquées * sont servies avec deux accompagnements au choix.",
        "featured": [("Assiette du Domaine*", "brochettes"), ("Assiette Chawarma poulet*", "chawarma"), ("Assiette libanaise", "mezzes")],
        "items": [
            d("Assiette végétarienne", "Hommos, moutabal batenjen, taboulé, 1 feuille de vigne, 1 samboussek fromage, 1 fatayer, 1 falafel", "15,5", veg=True),
            d("Assiette libanaise", "3 mezzes froides et 3 mezzes chaudes au choix", "16,5", img="mezzes"),
            d("Assiette Kafta*", "2 brochettes de bœuf haché", "16", img="kafta"),
            d("Assiette Taouk*", "2 brochettes de blanc de poulet mariné", "16", img="taouk"),
            d("Assiette mixte*", "1 brochette kafta et 1 brochette taouk", "16"),
            d("Assiette Chawarma poulet*", "Émincé de poulet rôti à la broche", "17", img="chawarma"),
            d("Assiette Chawarma bœuf*", "Émincé de bœuf au four", "18"),
            d("Assiette Agneau*", "2 brochettes d'agneau mariné", "19"),
            d("Assiette du Domaine*", "1 brochette d'agneau, 1 brochette kafta et 1 brochette taouk", "20", img="brochettes"),
            d("Assiette Chawarma mixte*", "", "21"),
            d("Assiette enfant", "1 brochette kafta ou 1 brochette taouk, accompagnée de riz, boulgour aux tomates ou pommes de terre rondelles", "9"),
        ],
        "note": "<strong>*Deux accompagnements au choix :</strong> taboulé, salade orientale, hommos, moutabal batenjen, riz, boulgour aux tomates, pommes de terre rondelles, batata harra. Accompagnement supplémentaire : 2,5 €.",
    },
    {
        "id": "viandes",
        "title": "Viandes & grillades",
        "intro": "À la pièce, pour composer sa propre table.",
        "items": [
            d("Soujouk", "Saucisse de bœuf épicée", "8", qty="7 pièces"),
            d("Chawarma bœuf", "Émincé de bœuf au four", "8"),
            d("Chawarma poulet", "Émincé de poulet rôti à la broche", "7,5"),
            d("Foie de volaille", "Foie de volaille flambé au jus de citron, ail", "7,5"),
            d("Jawaneh", "Ailes de poulet poêlées, sauce tomate, ail, citron, herbes de Provence", "6,5", qty="6 pièces"),
            d("Brochette kafta", "Brochette de bœuf haché, persil, oignon", "5", img="kafta"),
            d("Brochette taouk", "Brochette de blanc de poulet mariné", "5", img="taouk"),
            d("Brochette agneau", "Brochette d'agneau mariné, poivron, oignon", "5,5"),
        ],
    },
    {
        "id": "formules",
        "title": "Formules à partager",
        "intro": "La meilleure façon de découvrir la cuisine libanaise : un festival de mezzes au centre de la table.",
        "items": [
            d("Pour 2 personnes", "4 mezzes froides et 3 paires de mezzes chaudes", "35", img="mezzes-table"),
            d("Pour 4 personnes", "6 mezzes froides et 6 paires de mezzes chaudes", "60", img="mezzes"),
        ],
    },
    {
        "id": "menu-midi",
        "title": "Menu midi",
        "intro": "Du lundi au vendredi, hors jours fériés et week-end.",
        "lunch": True,
    },
    {
        "id": "sauces",
        "title": "Sauces",
        "intro": None,
        "items": [
            d("Purée d'ail", "", "2", veg=True),
            d("Crème de sésame", "", "2", veg=True),
        ],
    },
    {
        "id": "desserts",
        "title": "Desserts",
        "intro": "Pistache, fleur d'oranger, sirop parfumé : la douceur à la libanaise.",
        "featured": [("Mouhallabieh", "mouhallabieh-maison"), ("Knéfé", "knefe"), ("Baklawa", "baklawa")],
        "items": [
            d("Baklawa", "Feuilleté à la noix de cajou, pistache, sirop parfumé", "3,5", veg=True, qty="2 pièces", img="baklawa"),
            d("Bourma", "Cheveux d'ange grillés, pistache, sirop parfumé", "4,5", veg=True, qty="2 pièces"),
            d("Mouhallabieh", "Flan à la fleur d'oranger et aux éclats de pistache", "4", veg=True, img="mouhallabieh"),
            d("Knéfé", "Semoule grillée, fromage fondu, éclats de pistache, sirop parfumé", "7", veg=True, img="knefe"),
            d("Glace artisanale", "2 boules au choix : pistache ou achta (crème de lait à la fleur d'oranger, éclats de pistache)", "7", veg=True),
        ],
    },
    {
        "id": "boissons",
        "title": "Boissons",
        "intro": None,
        "items": [
            d("Citronnade de Batroun", "La citronnade de ma ville", "5", veg=True),
            d("Charab el toût", "Jus de concentré de mûre", "4", veg=True),
            d("Eau plate / Eau gazeuse", "", "2", veg=True),
            d("Coca-Cola / Coca-Cola zéro", "", "2", veg=True),
            d("7Up · Ice Tea · Oasis", "", "2", veg=True),
            d("Top Juice", "Jus d'ananas de la cour de récré", "2", veg=True),
            d("Café", "", "2", veg=True),
            d("Thé à la menthe", "", "3", veg=True),
        ],
    },
    {
        "id": "bieres-alcools",
        "title": "Bières & alcools",
        "intro": "L'abus d'alcool est dangereux pour la santé, à consommer avec modération.",
        "items": [
            d("Bière blonde libanaise", "", "5", veg=True),
            d("Heineken · Corona · Desperados", "", "4", veg=True),
            d("Ksara Arak", "L'anisé libanais, à allonger d'eau fraîche", "6", veg=True),
            d("Get 27", "", "5", veg=True),
            d("Jack Daniel's", "", "8", veg=True),
            d("Chivas Regal 12 ans", "", "8", veg=True),
        ],
        "wines": [
            ("Ksara Réserve du Couvent", "Rouge", "15", "24"),
            ("Ksara Sunset", "Rosé", "13", "22"),
            ("Ksara Château Blanc de Blancs", "Blanc", "13", "22"),
        ],
    },
]

LUNCH = [
    {"title": "Menu sandwich", "items": ["1 sandwich (agneau et soujouk +1 €)", "1 mezze chaude (kébbé boulette +1 €)", "1 baklawa", "1 boisson"], "price": "12"},
    {"title": "Menu sandwich & mezze froide", "items": ["1 sandwich (agneau et soujouk +1 €)", "1 mezze froide", "1 boisson"], "price": "13"},
    {"title": "Menu végétarien", "items": ["1 assiette végétarienne", "1 baklawa", "1 boisson (charab el toût et citronnade +3 €)"], "price": "16,5", "veg": True},
    {"title": "Menu assiette", "items": ["1 assiette kafta, taouk ou mixte*", "1 mezze chaude (kébbé boulette +1 €)", "1 boisson (charab el toût et citronnade +3 €)"], "price": "18", "feature": True},
]
