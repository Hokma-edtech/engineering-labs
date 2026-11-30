<div align="center">

# engineering-labs

**Projets pédagogiques d'ingénierie logicielle, testés automatiquement**
*Hands-on software engineering labs with automated tests (French)*

[![Tests](https://github.com/Hokma-edtech/engineering-labs/actions/workflows/ci.yml/badge.svg)](https://github.com/Hokma-edtech/engineering-labs/actions/workflows/ci.yml)
[![CodeQL](https://github.com/Hokma-edtech/engineering-labs/actions/workflows/codeql.yml/badge.svg)](https://github.com/Hokma-edtech/engineering-labs/actions/workflows/codeql.yml)
[![Licence : MIT](https://img.shields.io/badge/licence-MIT-blue)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white)](requirements.txt)

</div>

Des problèmes qu'on rencontre en production, réduits à un fichier à écrire et des tests qui disent si c'est juste.
Pas de vidéo : un énoncé précis, des pièges nommés, une correction de référence à ne lire qu'après avoir essayé.

## Les labs

| Lab | Problème | Notions |
|---|---|---|
| [01 — Limiteur de débit](labs/01-limiteur-debit) | Refuser les rafales sans gêner l'usage normal | Seau de jetons, horloge monotone, tests déterministes |
| [02 — Pagination par curseur](labs/02-pagination-curseur) | Paginer une liste qui change sans sauter ni répéter | Tri total, curseur opaque, intégrité |
| [03 — Réessais et gigue](labs/03-reessais-backoff) | Réessayer sans aggraver une panne | Attente exponentielle, gigue complète, aléa reproductible |

## Démarrer

```bash
git clone https://github.com/Hokma-edtech/engineering-labs.git
cd engineering-labs
pip install -r requirements.txt
python -m pytest labs/01-limiteur-debit      # échoue tant que src/limiteur.py n'est pas écrit
```

Écrivez votre code dans `labs/<lab>/src/`. Les tests sont dans `labs/<lab>/tests/`.

## Comment les tests sont vérifiés

```mermaid
flowchart LR
    T[tests/] -->|HOKMA_IMPL=solutions| R[solutions/ : doivent passer]
    T -->|par défaut| S[src/ code de départ : doit échouer]
    R --> CI{Intégration continue}
    S --> CI
    CI -->|les deux conditions| OK[Lab valide]
```

Un test qui passerait sur le code de départ ne vérifierait rien : l'intégration continue l'interdit.

## Lien avec Hokma Académie

Ces labs sont ouverts et indépendants des exercices des parcours payants. Sur
[academie.hokma.ci](https://academie.hokma.ci), les exercices sont exécutés et corrigés sur nos serveurs, avec des
tests cachés, un suivi des compétences et un certificat vérifiable.

## Contribuer

Propositions de labs bienvenues : un problème réel, un énoncé testable, une référence, des tests qui échouent sur le
code de départ. Voir [`CONTRIBUTING.md`](CONTRIBUTING.md) · [`SECURITY.md`](SECURITY.md) · [`CHANGELOG.md`](CHANGELOG.md)

---

<sub>Maintenu par <a href="https://academie.hokma.ci">Hokma Académie</a>, Abidjan.</sub>
