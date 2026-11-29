---
id: quick-start
title: Premiers pas
description: Installer, créer un premier Skill et connecter un client IA.
section: Bien démarrer
order: 1
revision: 6
sourceRevision: 6
parent: welcome
kind: guide
previous: welcome
next: skills
---

## Préparer votre bibliothèque {#content}

**Objectif :** créer une Skill et confirmer qu’un client IA peut la lire.

**Prérequis :** un paquet adapté à votre plateforme et, pour les deux dernières étapes, un client MCP installé. La version 0.10.0 est disponible pour Windows et Linux x64. La bibliothèque s’utilise aussi sans IA.

```steps
{
  "items": [
    {
      "title": "Installer et ouvrir",
      "body": "Lancez l’installateur de votre plateforme, puis ouvrez CyAICodex depuis le lanceur, le raccourci ou l’icône CY. Conservez tout le dossier installé, dont `_internal`, `_cyinstall`, `_hooks` et `Documentation`. Python est fourni.",
      "result": "La page Bibliothèque s’affiche dans votre navigateur.",
      "troubleshooting": "[Windows](doc:windows#content) · [Aperçu Linux](doc:linux#content) · [Page inaccessible](doc:troubleshooting#startup)"
    },
    {
      "title": "Créer une première fiche",
      "body": "Dans **Bibliothèque > Nouveau skill**, donnez le titre « Relecture de documentation », un résumé et une consigne simple : « Vérifier les liens et préciser le résultat attendu de chaque étape. » Choisissez une catégorie et la portée **Globale**. Enregistrez comme brouillon.",
      "result": "La fiche se retrouve dans le filtre Brouillons. Elle reste exclue de MCP.",
      "troubleshooting": "Vérifiez les [champs et états](doc:skills#content), puis effacez les filtres de recherche."
    },
    {
      "title": "Relire et publier",
      "body": "Rouvrez la fiche, relisez-la, choisissez **Publiée** et enregistrez. Recherchez son titre dans Bibliothèque.",
      "result": "La fiche apparaît dans la liste des ressources publiées.",
      "troubleshooting": "Vérifiez l’état, la portée et les [filtres](doc:search#content)."
    },
    {
      "title": "Connecter votre client",
      "body": "Dans **Connexions > Configurer et tester**, choisissez un client installé, la portée globale et l’inclusion des globaux. Gardez la lecture seule pour cet essai. Configurez et testez, puis reconnectez MCP dans le client ou redémarrez ce client.",
      "result": "Le test de connexion réussit et le client peut lister les outils CyAICodex.",
      "troubleshooting": "Suivez le [guide de connexion](doc:mcp#content) ou la [configuration d’un autre client](doc:manual-setup#content)."
    },
    {
      "title": "Confirmer la lecture réelle",
      "body": "Dans le client IA, demandez de retrouver et lire « Relecture de documentation » dans CyAICodex. Le contexte, la recherche et la lecture utilisent `get_context`, `search_skills` et `get_skill`.",
      "result": "Le client lit le titre et les consignes que vous avez enregistrés dans la bonne portée.",
      "troubleshooting": "Si la fiche manque, vérifiez le [contexte et la publication](doc:troubleshooting#missing-resource). Un test réussi ne prouve pas à lui seul la lecture de cette fiche."
    }
  ]
}
```

Les checklists GitHub anglaise et française sont ajoutées une fois. Les mises à jour préservent vos adaptations. Continuez avec le [tutoriel de partage](doc:example-workflow#content) ou les [références d’images](doc:images#content).

## Illustration {#illustration}

```image
{"id": "quick-start-illustration", "src": "assets/images/skills-library.fr.jpg", "alt": "Bibliothèque : recherche, portée et Skills publiés.", "title": "Bibliothèque : recherche, portée et Skills publiés.", "controls": "minimal"}
```
