---
id: linux
title: Installation Linux et démarrage de session
description: Installer le build Linux, garder MCP actif et utiliser le coffre de session.
section: Bien démarrer
order: 13
revision: 3
sourceRevision: 3
parent: quick-start
kind: guide
previous: quick-start
next: skills
---

## Installer et démarrer {#content}

Utilisez l’installateur Linux x64 natif `.run`. Rendez-le exécutable avec `chmod +x CyAICodex-0.10.0-linux-x64-setup.run`, puis lancez-le depuis le bureau ou le terminal. Python est embarqué. Conservez tout le dossier installé, dont `_internal`, `_cyinstall`, `_hooks` et `Documentation`.

Le programme se trouve normalement dans `~/.local/opt/CyAICodex`. La bibliothèque est dans `$XDG_DATA_HOME/CyAICodex/data` (normalement `~/.local/share/CyAICodex/data`). Elle contient Skills, images et préférences. Sauvegardez tout ce dossier après arrêt du serveur. La désinstallation par défaut le conserve. Voir les [mises à jour et la désinstallation](updates.md#uninstall).

Ouvrez le lanceur installé ou l’icône de notification. Fermer le navigateur laisse le serveur local actif. Pour l’arrêter, utilisez le menu de l’icône ou `CyAICodex --stop`. Sans session graphique, utilisez `CyAICodex --headless --no-open` ; les connexions MCP stdio peuvent aussi le démarrer à la demande.

## Démarrer à l’ouverture de session {#startup}

Activez **Connexions > Disponibilité du serveur > Démarrer à l’ouverture de session**, ou la même commande depuis l’icône. CyInstaller gère l’entrée XDG de démarrage et conserve le port et la bibliothèque courants. Le lancement a lieu après connexion de l’utilisateur, pas avant. L’ordinateur doit rester éveillé.

Un bureau X11 nécessite une zone de notification ou un hôte AppIndicator compatible pour afficher l’icône. Une session minimale peut nécessiter un panneau. Le serveur MCP sans interface ne nécessite pas de bureau. Le rapport de validation indique les environnements graphiques testés ; les sessions Wayland non testées ne sont pas déclarées validées.

## Identifiants API {#keys}

Linux utilise le coffre **Secret Service** de la session, par exemple GNOME Keyring. Déverrouillez-le avant d’enregistrer des clés API. Une session sans bureau peut utiliser la variable d’environnement du fournisseur. Aucun repli ne stocke les clés en clair.

Les identifiants Windows protégés par DPAPI ne se déchiffrent pas sous Linux. Après copie d’une bibliothèque Windows arrêtée, reconnectez les fournisseurs API sous Linux. Skills et images restent distincts de ces identifiants chiffrés. Les comptes des clients natifs et les modèles s’installent et se connectent séparément.

## Mises à jour et documentation locale {#updates}

Le moteur CyInstaller installé vérifie les signatures de l’éditeur et les empreintes des paquets. Ouvrir sa fenêtre laisse l’application active ; accepter la mise à jour demande une fermeture normale, attend les requêtes du serveur, remplace les fichiers puis relance. Le démarrage est confirmé après vérification de la bibliothèque et du serveur. Le [guide de mise à jour](updates.md#content) décrit retour arrière et erreurs.

La documentation s’ouvre dans le lecteur `file://` embarqué. L’anglais est la langue par défaut, le français est inclus, et les identifiants de pages et sections sont communs. Aucun serveur documentaire, CDN ou accès Internet n’est nécessaire.
