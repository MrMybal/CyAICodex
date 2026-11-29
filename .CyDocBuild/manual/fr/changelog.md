---
id: changelog
title: Historique des versions
section: Au quotidien
order: 270
revision: 6
sourceRevision: 6
description: Évolutions visibles dans les versions publiées.
parent: updates
kind: guide
previous: updates
next: ""
---

## Versions publiées {#content}

## 0.10.0 {#v0-10-0}

- Adoption des releases signées CyInstaller, de la fenêtre de mise à jour, de la confirmation du démarrage et du retour arrière.
- Conservation de la bibliothèque et basculement depuis l’ancien installateur par setup hors ligne de confiance après préparation d’une destination occupée.
- Dossier proposé CyAICodex, choix d’un autre emplacement et procédure de déplacement avec conservation des données sans renommer les installations gérées.
- Manuel anglais/français CyDoc 0.2.0 actualisé en réutilisant les binaires applicatifs validés.

## 0.9.1 {#v0-9-1}

- Mise à jour du lecteur CyDoc embarqué : recherche dans l’en-tête, Ctrl+K, arborescence, descriptions des titres, thèmes et reprise de lecture.
- Guides utilisateur et références publiques MCP/Python complets en anglais et en français, avec captures et schémas localisés.
- Consignes pour les IA séparées dans DocAI.md ; fichiers de génération exclus du manuel installé.
- Installation de Documentation/Documentation.html à côté de l’exécutable et conservation des liens de chapitres et des accès à l’aide.

## 0.9.0 {#v0-9-0}

- Migration de toute la documentation anglaise et française vers le lecteur local CyDoc embarqué.
- Ouverture de l’aide depuis Documentation, l’aide contextuelle, F1, l’icône Windows ou --open-help, sans serveur documentaire.
- Conservation des identifiants de chapitres et des anciens liens compatibles ; zoom et agrandissement des images dans la fenêtre.

## 0.8.0 {#v0-8-0}

- Ajout d’une rubrique Documentation complète hors connexion, en anglais et en français, avec l’anglais par défaut.
- Vingt chapitres consultables par recherche couvrent les Skills, images, projets, connexions MCP, fournisseurs, droits, sauvegardes, mises à jour et dépannage.
- Captures bilingues et schémas accessibles embarqués ; ouverture séparée du manuel et impression du chapitre choisi.
- Licence AGPL v3 incluse dans l’installateur et l’application installée.

## 0.7.1 {#v0-7-1}

- Aide de connexion adaptée à chaque client avec l’outil MCP en lecture seule get_setup_guide.
- Téléchargement d’un guide Markdown anglais ou français depuis Connexions pour le partager avec une IA avant sa connexion.
- Liens de découverte du guide dans /mcp-info, avec étapes de vérification et de dépannage.

## 0.7.0 {#v0-7-0}

- Renommage des méthodes de la bibliothèque en Skills et adoption de noms anglais pour les dossiers source et scripts.
- Exemple de Skill de confidentialité GitHub dans les deux langues. Les adaptations existantes sont conservées ; seule la langue manquante est ajoutée.
- Outils MCP search_skills, get_skill, create_skill et update_skill, avec maintien des anciens noms pour les clients existants.
- Notes de version regroupées dans cet historique. L’anglais reste la langue d’interface par défaut ; le français est disponible.

## 0.6.3 {#v0-6-3}

- Anglais par défaut en préservant les préférences de langue enregistrées.
- Présentation du dépôt en anglais et documentation française séparée.

## 0.6.2 {#v0-6-2}

- Composants partagés installés une seule fois au lieu d’une extraction dans Temp à chaque lancement.

## 0.6.1 {#v0-6-1}

- Exemple de checklist avant publication GitHub.

## 0.6.0 {#v0-6-0}

- Installateur Windows, transport MCP intégré et mises à jour depuis les releases GitHub.

## 0.5.0 {#v0-5-0}

- Connecteurs Antigravity, Command Code, CodeBuddy, OpenRouter et LM Studio.
- Bibliothèque locale existante, portées par projet, références d’images, assistant, icône Windows et interface bilingue.

Les anciennes notes restent dans l’historique Git.
