---
id: example-workflow
title: Exemple : une checklist GitHub partagée
description: Partager une checklist de publication et une référence de logo réutilisable.
section: Bibliothèque
order: 18
revision: 3
sourceRevision: 3
parent: skills
kind: guide
previous: mcp
next: assistant
---

## Réutiliser une procédure relue {#content}

**Objectif :** rendre une checklist de publication accessible à un client travaillant sur un projet précis.

**Prérequis :** une bibliothèque ouverte, un client MCP configuré et la checklist GitHub fournie ou une procédure à vous. Ce tutoriel ne publie rien sur GitHub.

```steps
{
  "items": [
    {
      "title": "Préparer le projet",
      "body": "Dans **Projets et types**, créez le type « Application web », puis un projet « Démo » lié à ce type.",
      "result": "Le projet Démo affiche le type Application web."
    },
    {
      "title": "Adapter la checklist",
      "body": "Ouvrez la checklist GitHub, adaptez-la à votre processus et relisez-la. Choisissez la portée **Projet précis > Démo**, puis **Publiée**, et enregistrez.",
      "result": "La fiche apparaît parmi les ressources publiées du projet Démo."
    },
    {
      "title": "Régler le contexte du client",
      "body": "Configurez une connexion en lecture seule liée à Démo. Activez **Inclure les globaux** si votre procédure utilise aussi des consignes communes. Reconnectez le client.",
      "result": "Le contexte retourné par `get_context` correspond à Démo et à vos choix d’accès."
    },
    {
      "title": "Essayer la consultation",
      "body": "Demandez au client de lire cette checklist et d’examiner les changements prévus pour votre projet, puis de présenter sa relecture sans publier.",
      "result": "La réponse s’appuie sur la checklist enregistrée. Si elle manque, vérifiez la [portée et l’état](doc:troubleshooting#missing-resource)."
    }
  ]
}
```

## Ajouter une référence de logo {#image-reference}

Pour appliquer le même principe à une image, [importez l’original approuvé](doc:images#content). Précisez le monogramme CY et la transparence à préserver, puis publiez dans la portée du projet. Demandez au client de lire les règles et l’original avant de proposer une variante. L’original téléchargé doit rester identique au fichier importé ; une variante visuelle devient une nouvelle ressource.

## Faire évoluer la procédure {#improve}

Après un essai, modifiez la fiche dans l’éditeur et vérifiez son [historique](doc:history#content). Pour une modification via MCP, autorisez explicitement l’enregistrement et donnez l’écriture uniquement à la connexion voulue. Une mise à jour utilise la version courante ; en cas de conflit, relisez et comparez avant d’enregistrer.

Une checklist guide la relecture des fichiers et livrables réels. Elle ne garantit pas l’absence de fuite et ne donne pas une autorisation générale de push ou de publication.
