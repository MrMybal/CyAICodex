---
id: welcome
title: Bienvenue et fonctionnement
description: Comprendre la bibliothèque locale et choisir un parcours selon votre objectif.
section: Bien démarrer
order: 0
revision: 3
sourceRevision: 3
kind: guide
previous: ""
next: quick-start
---

## Votre bibliothèque partagée {#content}

CyAICodex rassemble des consignes réutilisables (Skills) et des références visuelles dans une bibliothèque locale. Rédigez une procédure une fois, relisez-la et publiez-la pour les clients IA qui travaillent sur les projets concernés.

Une **Skill** décrit quand et comment accomplir une tâche. Une **ressource image** conserve un original avec ses règles de préservation. Une **connexion MCP** donne à un client accès aux ressources publiées dans une portée définie : globale, type de projet ou projet précis.

## Choisir votre point de départ {#start}

| Votre objectif | Parcours conseillé |
| --- | --- |
| Première utilisation | [Prise en main](doc:quick-start#content), puis [créer une Skill](doc:skills#content). |
| Partager avec une IA | [Portées et projets](doc:projects#content), puis [connecter un client](doc:mcp#content). |
| Essayer un cas complet | [Tutoriel : checklist partagée](doc:example-workflow#content). |
| Rédiger avec un modèle | [Assistant intégré](doc:assistant#content) et [choix du fournisseur](doc:providers#content). |
| Protéger ou réparer la bibliothèque | [Sauvegarde](doc:backup#content), [mises à jour](doc:updates#content) et [dépannage](doc:troubleshooting#content). |

## Une bibliothèque, plusieurs clients {#diagram-1}

```diagram
{
  "type": "flow",
  "title": "Une bibliothèque, plusieurs clients",
  "nodes": [
    {
      "id": "n0",
      "label": "Vous et le navigateur",
      "x": 0,
      "y": 20,
      "width": 240
    },
    {
      "id": "n1",
      "label": "Serveur local CyAICodex",
      "x": 280,
      "y": 20,
      "width": 240
    },
    {
      "id": "n2",
      "label": "Vos clients IA",
      "x": 560,
      "y": 20,
      "width": 240
    }
  ],
  "edges": [
    {
      "from": "n0",
      "to": "n1"
    },
    {
      "from": "n1",
      "to": "n2"
    }
  ],
  "description": "Le navigateur gère la bibliothèque ; les clients IA consultent les ressources publiées via le serveur MCP local."
}
```

- **Vous et le navigateur** — Créer, classer et relire les ressources.
- **Serveur local CyAICodex** — Conserver la bibliothèque et répondre aux clients MCP.
- **Vos clients IA** — Codex, Claude, OpenCode ou un autre client MCP.

Le navigateur est l’interface. Le processus local fait tourner le serveur ; fermer l’onglet le laisse accessible tant que la machine est éveillée. La version Windows publiée et l’aperçu Linux utilisent ce principe. Consultez les conditions propres à [Windows](doc:windows#content) ou [Linux](doc:linux#content) avant l’installation.

L’assistant intégré aide à préparer du contenu avec le fournisseur choisi. Sa connexion au fournisseur est distincte de l’accès MCP d’un client externe. L’accès aux outils ne garantit pas qu’un agent les consultera : ses instructions et votre demande guident leur utilisation.

Ce manuel, ses captures et ses schémas sont embarqués. Leur lecture ne nécessite ni serveur applicatif, ni Internet, ni compte IA. Les services externes et les téléchargements en ligne nécessitent leur propre accès.

Les boutons Précédent/Suivant suivent un parcours d’apprentissage ; l’arbre permet de consulter directement un sujet. Voir les [commandes de lecture et de recherche](doc:language#reader). Les captures contiennent des données de démonstration.
