---
id: backup
title: Export, sauvegarde complète et restauration
description: Choisir un export JSON ou sauvegarder et restaurer toute la bibliothèque.
section: Au quotidien
order: 14
revision: 3
sourceRevision: 3
kind: guide
previous: assistant
next: updates
---

## Protéger votre bibliothèque {#content}


Un export JSON sert à consulter ou partager les Skills. Une copie complète du dossier de données permet de restaurer la bibliothèque.

## Choisir la sauvegarde adaptée {#diagram-1}

```diagram
{
  "type": "flow",
  "title": "Choisir la sauvegarde adaptée",
  "nodes": [
    {
      "id": "need",
      "label": "À conserver ?",
      "x": 0,
      "y": 95,
      "width": 180
    },
    {
      "id": "export",
      "label": "Export JSON des Skills",
      "x": 240,
      "y": 0,
      "width": 240
    },
    {
      "id": "backup",
      "label": "Copie complète de data",
      "x": 240,
      "y": 190,
      "width": 240
    },
    {
      "id": "restore",
      "label": "Restaurer toute la copie",
      "x": 560,
      "y": 190,
      "width": 240
    }
  ],
  "edges": [
    {
      "from": "need",
      "to": "export",
      "label": "Fiches seules"
    },
    {
      "from": "need",
      "to": "backup",
      "label": "Toutes les données"
    },
    {
      "from": "backup",
      "to": "restore"
    }
  ],
  "description": "Choisissez l’export JSON pour les fiches Skills ou une copie du dossier de données arrêté pour restaurer toute la bibliothèque."
}
```

- **Exporter** — JSON : Skills et classement à consulter ou partager.
- **Tout sauvegarder** — Arrêter CyAICodex et copier tout data.
- **Restaurer** — Arrêter, préserver data courant et restaurer une copie complète.

Exporter la bibliothèque, en bas de Bibliothèque, télécharge skills.json : fiches et classement, sans clés ni jetons. Ce n’est pas une sauvegarde complète des images, réglages, identifiants et historiques. Cette version n’a pas de bouton général d’import JSON.

## Sauvegarde complète {#full-backup}

1. Quittez et arrêtez le serveur de l’icône. Fermez ou déconnectez les clients MCP pour éviter sa relance immédiate.
2. Repérez le dossier de données dans le tableau ci-dessous, puis copiez-le intégralement vers votre sauvegarde. L’option `--data-dir` peut remplacer cet emplacement.
3. Gardez ensemble originaux, base et fichiers SQLite associés. Protégez la copie : elle peut contenir des consignes privées et informations de connexion.

| Installation | Dossier de données par défaut |
| --- | --- |
| Windows installé | `%LOCALAPPDATA%\CyAICodex\data` |
| Linux, installé ou source | `$XDG_DATA_HOME/CyAICodex/data`, généralement `~/.local/share/CyAICodex/data` |
| Version source ou portable Windows | `data/` à côté de l’application, sauf configuration différente |

## Restaurer {#restore}

1. Arrêtez à nouveau serveur et clients. Conservez le dossier data courant séparément pour revenir en arrière.
2. Restaurez la copie complète à l’emplacement prévu et rouvrez CyAICodex.
3. Vérifiez des Skills, originaux d’images, historique et connexions.

```callout
{"type": "tip", "title": "À retenir", "body": "Les identifiants DPAPI sont liés au compte et profil Windows d’origine. Un autre compte ou PC peut imposer une nouvelle saisie. Les anciennes bases peuvent utiliser methodes.sqlite3 ; les nouvelles skills.sqlite3. Ne renommez ni ne fusionnez des bases ouvertes."}
```

Sous Linux, les clés API utilisent le trousseau Secret Service de la session, distinct du dossier de données. Une copie de `data/` ne rend pas ces clés portables. Reconnectez les fournisseurs sur la machine de destination. Une restauration réussie permet d’ouvrir les fiches, originaux et historiques attendus ; retestez ensuite les connexions.
