# drug-label-structurizer (Structuration des notices) v0.2.2

> Structure fidèlement les notices en 12 modules alignés sur les chapitres NMPA et un JSON validable, avec sorties Markdown / HTML / fiche / patient / comparaison. Toute sortie doit être relue par un pharmacien.

![STRUCTURE](https://img.shields.io/badge/STRUCTURE-555555?style=flat-square) ![NMPA](https://img.shields.io/badge/NMPA-1f6feb?style=flat-square) ![SPL](https://img.shields.io/badge/SPL-2da44e?style=flat-square) ![JSON](https://img.shields.io/badge/JSON-8250df?style=flat-square) ![VALIDATION](https://img.shields.io/badge/VALIDATION-d73a49?style=flat-square) ![QA](https://img.shields.io/badge/QA-f66a0a?style=flat-square) ![OFFLINE](https://img.shields.io/badge/OFFLINE-2da44e?style=flat-square) ![OCR](https://img.shields.io/badge/OCR-0f9b8e?style=flat-square) ![MARKDOWN](https://img.shields.io/badge/MARKDOWN-0f9b8e?style=flat-square) ![HTML](https://img.shields.io/badge/HTML-1f6feb?style=flat-square) ![PATIENT](https://img.shields.io/badge/PATIENT-dfb317?style=flat-square) ![CARD](https://img.shields.io/badge/CARD-2da44e?style=flat-square) ![COMPARE](https://img.shields.io/badge/COMPARE-8250df?style=flat-square) ![COMPLIANCE](https://img.shields.io/badge/COMPLIANCE-d73a49?style=flat-square) ![PYTHON](https://img.shields.io/badge/PYTHON-1f6feb?style=flat-square) ![LICENSE](https://img.shields.io/badge/LICENSE-555555?style=flat-square) ![MIT](https://img.shields.io/badge/MIT-1f6feb?style=flat-square)

**Langue / Language:** [中文](README.md) · [English](README_EN.md) · [日本語](README_JA.md) · [한국어](README_KO.md) · [Français](README_FR.md) · [Русский](README_RU.md)

---

## Étiquettes

![Notice médicament](https://img.shields.io/badge/Notice%20m%C3%A9dicament-lightgrey?style=flat-square) ![12 modules](https://img.shields.io/badge/12%20modules-lightgrey?style=flat-square) ![Chapitres NMPA](https://img.shields.io/badge/Chapitres%20NMPA-lightgrey?style=flat-square) ![FDA SPL](https://img.shields.io/badge/FDA%20SPL-lightgrey?style=flat-square) ![JSON Schema](https://img.shields.io/badge/JSON%20Schema-lightgrey?style=flat-square) ![Provenance par champ](https://img.shields.io/badge/Provenance%20par%20champ-lightgrey?style=flat-square) ![Validation mot pour mot](https://img.shields.io/badge/Validation%20mot%20pour%20mot-lightgrey?style=flat-square) ![Version points clés](https://img.shields.io/badge/Version%20points%20cl%C3%A9s-lightgrey?style=flat-square) ![Version complète](https://img.shields.io/badge/Version%20compl%C3%A8te-lightgrey?style=flat-square) ![Version patient](https://img.shields.io/badge/Version%20patient-lightgrey?style=flat-square) ![Adaptée aux seniors](https://img.shields.io/badge/Adapt%C3%A9e%20aux%20seniors-lightgrey?style=flat-square) ![Fiche rapide](https://img.shields.io/badge/Fiche%20rapide-lightgrey?style=flat-square) ![Comparaison multi-médicaments](https://img.shields.io/badge/Comparaison%20multi-m%C3%A9dicaments-lightgrey?style=flat-square) ![Relecture pharmacien](https://img.shields.io/badge/Relecture%20pharmacien-lightgrey?style=flat-square) ![Conformité](https://img.shields.io/badge/Conformit%C3%A9-lightgrey?style=flat-square) ![Hors ligne](https://img.shields.io/badge/Hors%20ligne-lightgrey?style=flat-square) ![Stdlib Python](https://img.shields.io/badge/Stdlib%20Python-lightgrey?style=flat-square) ![Compétence WorkBuddy](https://img.shields.io/badge/Comp%C3%A9tence%20WorkBuddy-lightgrey?style=flat-square)

---

## Sommaire

- [Contexte](#contexte)
- [Fonctionnalités](#fonctionnalités)
- [Structure du dossier](#structure-du-dossier)
- [Installation](#installation)
- [Démarrage rapide](#démarrage-rapide)
- [Utilisation des scripts](#utilisation-des-scripts)
- [Conformité et avertissement](#conformité-et-avertissement)
- [Journal des modifications](#journal-des-modifications)
- [Licence](#licence)

---

## Contexte

Les notices de médicaments sont longues, techniques et rédigées de façon hétérogène. L'extraction manuelle est lente, la granularité varie et la traçabilité est difficile ; une IA générale peut inventer une posologie ou omettre un avertissement.

Cette compétence normalise le processus : squelette de 12 modules et champs JSON unifiés, règles explicites pour les données manquantes, complétées ou divergentes, validation structurelle et mot pour mot par script, et passage obligatoire par une revue humaine.

---

## Fonctionnalités

- **Squelette 12 modules** : correspondance un à un avec les chapitres NMPA, dont avertissement, essais cliniques, abus et dépendance, dates d'approbation/révision ; prend en charge les sections de MTC.
- **JSON Schema validable (draft-07)** : 12 modules obligatoires ; champs absents marqués `未提及` / `不适用` ; « 尚不明确 » de la source conservé tel quel ; tout contenu non original doit avoir une provenance.
- **Quatre annotations** : `未提及` / `不适用` / `【联网补充】` / `【监管差异】`, reliées aux références numérotées en fin de document.
- **Script de validation** : structure plus contrôles sémantiques — identifiants de référence, cohérence des annotations, vérification mot pour mot et des nombres, alerte « 尚不明确 » pour la MTC.
- **Rendu** : Markdown, HTML (sommaire, impression A4, grand caractère), fiche rapide mono-médicament, comparaison multi-médicaments.
- **Modèle version patient** : template simplifié adapté aux seniors, avec garde-fous de conformité.
- **Exemple fictif** : parcours complet source → JSON → rendu.

---

## Structure du dossier

```
drug-label-structurizer/
├── SKILL.md                    # fichier principal
├── README*.md                  # six README linguistiques
├── references/
│   ├── json_schema.md          # guide des champs (humain)
│   └── structured_drug_label.schema.json
├── scripts/
│   ├── label_common.py
│   ├── validate_label.py       # validation + QA
│   ├── render.py               # JSON → MD / HTML / fiche
│   └── compare.py              # comparaison
├── assets/
│   ├── label_html_template.html
│   ├── patient_version_template.md
│   └── skill_icon_512.png
└── examples/                   # exemple fictif
```

---

## Installation

Copiez le dossier dans le répertoire des compétences utilisateur WorkBuddy :

- Windows : `C:\Users\<utilisateur>\.workbuddy\skills\drug-label-structurizer\`
- macOS / Linux : `~/.workbuddy/skills/drug-label-structurizer/`

Les scripts nécessitent Python 3.8+ (bibliothèque standard uniquement) ; `jsonschema` est utilisé automatiquement s'il est installé.

---

## Démarrage rapide

Joignez une notice dans WorkBuddy et indiquez la sortie souhaitée, par exemple :

- « Structure cette notice et donne Markdown et JSON »
- « Fais une version patient (grand caractère) »
- « Compare les notices A et B en tableau »

Par défaut seule la notice fournie est utilisée ; l'IA demande avant toute recherche web. Après validation et avant l'édition du rapport, l'IA liste toutes les versions possibles pour votre choix.

---

## Utilisation des scripts

```bash
python scripts/validate_label.py label.json --source label_source.txt --report label_qa.md
python scripts/render.py label.json --format md
python scripts/render.py label.json --format html          # --large pour grand caractère
python scripts/render.py label.json --format card
python scripts/compare.py a.json b.json -o compare.md
python scripts/validate_label.py examples/demo_label.json --source examples/demo_source.txt
```

Codes de sortie de `validate_label.py` : 0 aucune erreur, 1 erreurs à corriger, 2 problème d'arguments.

---

## Conformité et avertissement

- Cette compétence ne fait qu'organiser l'information ; elle **ne constitue pas un avis médical** et ne remplace pas le jugement professionnel.
- Les résultats de l'IA doivent être relus par un professionnel de santé qualifié avant utilisation.
- Les sorties ne doivent pas servir à la publicité ou à la promotion de médicaments ; la version patient des médicaments sur ordonnance est réservée à l'information au sein d'un établissement ; les tableaux comparatifs se contentent de citer la source sans classement.
- Aucune information personnelle de patient n'est téléversée ou enregistrée.
- Tous les noms de médicaments, entreprises et numéros d'approbation dans les exemples sont fictifs.

---

## Journal des modifications

### 0.2.2 (2026-11-25)
- La fiche rapide gagne une section « Registre des corrections de la source » ; numéro de version et journal complétés.
- Ajout de la version patient et de la version grand caractère (19pt, impression 16pt) ; posologie, contre-indications et effets indésirables graves copiés mot pour mot.
- Ajout d'une icône 512×512 générée avec la seule bibliothèque standard, sans dépendance de police.

### 0.2.1 (2026-11-25)
- La version « points clés » devient la sortie par défaut ; points et tableaux vérifiés segment par segment et cellule par cellule.
- Avertissement présenté comme l'encadré noir d'origine ; tableaux de fréquence et différentiel néphrotoxicité/rejet inclus mot pour mot.
- Mécanisme de correction (`meta.corrections`) ; correction uniquement après confirmation de l'utilisateur.
- Avant le rapport, toutes les versions possibles sont listées pour choix.

### 0.2.0 (2026-11-24)
- Schema réécrit : 12 modules obligatoires, provenance par champ, structure `items` générique ; noms de chapitres alignés sur la NMPA.
- Ajout des scripts de validation/rendu/comparaison, du modèle patient et d'un exemple fictif.
- Modèle HTML : polices libres d'abord, impression A4, grand caractère, corrections de conformité.

### 0.1.0
- Version initiale.

---

## Licence

MIT License.
