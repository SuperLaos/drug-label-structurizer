# drug-label-structurizer (Structuration des notices) v0.2.2

> Structure fidèlement les notices en 12 modules alignés sur les chapitres NMPA et un JSON validable, avec sorties Markdown / HTML / fiche / patient / comparaison. Toute sortie doit être relue par un pharmacien.

[![STRUCTURE](assets/badges/badge_structure.svg)](README.md)
[![NMPA](assets/badges/badge_nmpa.svg)](README.md#功能)
[![SPL](assets/badges/badge_spl.svg)](references/json_schema.md)
[![JSON](assets/badges/badge_json.svg)](references/structured_drug_label.schema.json)
[![VALIDATION](assets/badges/badge_validation.svg)](scripts/validate_label.py)
[![QA](assets/badges/badge_qa.svg)](README.md#合规与免责)
[![OFFLINE](assets/badges/badge_offline.svg)](README.md)
[![OCR](assets/badges/badge_ocr.svg)](README.md)
[![MARKDOWN](assets/badges/badge_markdown.svg)](scripts/render.py)
[![HTML](assets/badges/badge_html.svg)](assets/label_html_template.html)
[![PATIENT](assets/badges/badge_patient.svg)](assets/patient_version_template.md)
[![CARD](assets/badges/badge_card.svg)](scripts/render.py)
[![COMPARE](assets/badges/badge_compare.svg)](scripts/compare.py)
[![COMPLIANCE](assets/badges/badge_compliance.svg)](README.md#合规与免责)
[![PYTHON](assets/badges/badge_python.svg)](scripts/)
[![LICENSE](assets/badges/badge_license.svg)](LICENSE)
[![MIT](assets/badges/badge_mit.svg)](LICENSE)

**Langue / Language:** [中文](README.md) · [English](README_EN.md) · [日本語](README_JA.md) · [한국어](README_KO.md) · [Français](README_FR.md) · [Русский](README_RU.md)

---

## Étiquettes

`Notice médicament` `12 modules` `Chapitres NMPA` `FDA SPL` `JSON Schema` `Provenance par champ` `Validation mot pour mot` `Version points clés` `Version complète` `Version patient` `Adaptée aux seniors` `Fiche rapide` `Comparaison multi-médicaments` `Relecture pharmacien` `Conformité` `Hors ligne` `Stdlib Python` `Compétence WorkBuddy`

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

- **Squelette 12 modules** : correspondance un à un avec les chapitres NMPA, dont avertissement, essais cliniques, abus et dépendance, dates d'approbation/révision ; prend en charge la section MTC *fonctions et indications*.
- **JSON Schema validable (draft-07)** : 12 modules obligatoires ; champs absents marqués *non mentionné* / *non applicable* ; la formulation *pas clair* de la source est conservée telle quelle ; tout contenu non original doit avoir une provenance.
- **Quatre annotations** : *non mentionné* / *non applicable* / *complément en ligne* / *écart réglementaire*, reliées aux références numérotées en fin de document.

- **Script de validation** : structure plus contrôles sémantiques — identifiants de référence, cohérence des annotations, vérification mot pour mot et des nombres, alerte *pas clair* pour la MTC.
- **Rendu** : Markdown, HTML (sommaire, impression A4, grand caractère), fiche rapide mono-médicament, comparaison multi-médicaments.
- **Modèle version patient** : template simplifié adapté aux seniors, avec garde-fous de conformité.
- **Exemple fictif** : parcours complet source → JSON → rendu.

│   ├── multilingual_terms.json).

---

## Structure du dossier

```
drug-label-structurizer/
├── SKILL.md                    # fichier principal
├── README*.md                  # six README linguistiques
├── references/
│   ├── json_schema.md          # guide des champs (humain)
│   ├── multilingual_terms.json  # table de correspondance multilingue
│   └── structured_drug_label.schema.json
├── scripts/
│   ├── label_common.py
│   ├── validate_label.py       # validation + QA
│   ├── render.py               # JSON → MD / HTML / fiche
│   └── compare.py              # comparaison
├── assets/
│   ├── label_html_template.html
│   ├── patient_version_template.md
│   └── badges/                               # README local SVG badges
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

### 0.2.3 (2026-11-27)
- Ajout d’une table de correspondance multilingue : l’IA convertit toute demande dans la langue choisie en valeurs chinoises internes ; le validateur normalise les alias.
- README en six langues complètes avec fonctionnalités localisées ; badges SVG locaux individuels remplaçant les liens shields.io (403).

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

> Note : le JSON utilise en interne des valeurs chinoises fixes. Décrivez votre besoin dans la langue de votre choix : l’IA les convertit automatiquement, inutile de saisir du chinois. Voir la [table de correspondance multilingue](references/multilingual_terms.json).
