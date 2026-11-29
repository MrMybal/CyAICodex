---
id: updates
title: Mises à jour, migration et désinstallation
description: Chercher une mise à jour, migrer une bibliothèque portable ou désinstaller.
section: Au quotidien
order: 15
revision: 5
sourceRevision: 5
kind: guide
previous: backup
next: ""
---

## Mises à jour signées avec CyInstaller {#content}

À partir de la 0.10.0, Paramètres > Mises à jour utilise le moteur CyInstaller installé. Les builds de développement désactivent les mises à jour. Un moteur ou un reçu manquant nécessite une réparation ; l'application ne reprend pas l'ancien updater.

1. Enregistrez vos modifications puis choisissez Vérifier les mises à jour. Une recherche explicite est immédiate ; les recherches automatiques respectent l'intervalle de six heures du moteur et votre préférence.
2. Choisissez stable ou bêta et, si souhaité, le préchargement des mises à jour vérifiées. Précharger n'installe rien. Les fichiers publics des releases GitHub sont consultés sans identifiants Git ni jeton personnel.
3. Choisissez Ouvrir CyInstaller. Sa fenêtre présente les notes de version et vérifie la signature de l'éditeur et l'intégrité du paquet avant application.
4. Plus tard laisse le serveur actif. Si vous acceptez, le moteur demande une fermeture normale, attend l'arrêt du logiciel et des ponts MCP, remplace le programme puis le relance. Les clients peuvent devoir se reconnecter.

L'application confirme son démarrage seulement après initialisation correcte de la bibliothèque et du serveur local. Après plusieurs lancements non confirmés, CyInstaller propose un retour arrière. Une recherche échouée affiche son erreur et son code moteur, jamais « à jour ». Les résultats en cache hors connexion sont signalés.

## Premier basculement et bibliothèques portables {#portable-migration}

Le premier setup CyInstaller est une transition manuelle depuis l’ancien installateur. Téléchargez le setup hors ligne depuis une release de confiance ; l’ancien updater fondé sur SHA-256 ne peut pas authentifier ce nouveau canal éditeur.

1. Arrêtez CyAICodex, son ancien updater et les clients MCP susceptibles de le relancer. Sauvegardez tout le dossier de données arrêté hors des dossiers programme et vérifiez cette copie.
2. La destination Windows proposée est `%LOCALAPPDATA%\Programs\CyAICodex` ; sous Linux, `~/.local/opt/CyAICodex`. Vous pouvez choisir un autre dossier avec les permissions nécessaires. Le moteur refuse une cible non vide avant toute action de migration.
3. Si l’ancien programme occupe la destination prévue, utilisez d’abord son désinstalleur officiel en conservant la bibliothèque, puis vérifiez que le dossier programme est disponible. Ne supprimez aucun fichier utilisateur non identifié et n’ajoutez pas de suffixe pour contourner le refus. Gardez l’ancien installateur de confiance et la sauvegarde pour la récupération.
4. Exécutez le nouveau setup dans la destination disponible. La bibliothèque Windows reste dans `%LOCALAPPDATA%\CyAICodex\data` ; Linux conserve `$XDG_DATA_HOME/CyAICodex/data`. Skills, images, jetons, réglages et langue ne sont pas déplacés avec le programme.
5. Ouvrez l’application, vérifiez la bibliothèque et retestez les clients dans **Connexions > Configurer et tester**. Les autres réglages clients restent conservés. Gardez la sauvegarde jusqu’à cette vérification.

## Installation existante dans un dossier avec suffixe {#existing-directory}

Un nouveau chemin par défaut ne déplace pas une installation existante. Une mise à jour CyInstaller garde son dossier enregistré, même s’il porte encore l’ancien suffixe `-CyInstaller` ; vous pouvez continuer à l’utiliser ainsi.

Pour changer d’emplacement, arrêtez serveur et clients, sauvegardez toute la bibliothèque hors du programme, puis utilisez la désinstallation normale **avec conservation des données**. Réinstallez avec le setup de confiance dans le dossier `CyAICodex` proposé ou un emplacement personnalisé disponible. Rouvrez la bibliothèque et reconfigurez/testez les clients MCP si leurs chemins ont changé. Les clés API peuvent dépendre du compte ou du trousseau d’origine.

Ne renommez pas le dossier installé et ne modifiez ni reçu `_cyinstall`, ni registre à la main. Cette version ne propose pas de déplacement automatique des installations gérées.

Pour une bibliothèque portable, arrêtez-la et copiez **tout son dossier data** vers le dossier de données canonique indiqué ci-dessus **avant le premier setup**, seulement si la destination est absente ou vide. Gardez l'original et une sauvegarde externe. Une bibliothèque existante ne doit pas être écrasée ; aucune fusion automatique n'est prévue. Reconfigurez les chemins MCP portables depuis Connexions. L'ancien argument Inno `/LEGACYDATA` n'est pas accepté par CyInstaller.

## Réparation et désinstallation {#uninstall}

Utilisez la fenêtre de maintenance du setup installé ou les applications Windows pour CyAICodex. La désinstallation par défaut conserve configuration et bibliothèque ; le nettoyage destructif est une option explicite distincte. La bibliothèque SQLite contient à la fois contenus et préférences : conservez les **données** pour garder Skills, images et réglages. Les identifiants chiffrés peuvent dépendre du compte Windows. Désinstaller ne révoque pas les comptes fournisseurs et ne supprime pas toutes les configurations des clients IA.

Gardez `_internal`, `Documentation` et le dossier `_cyinstall` du moteur à côté de l'exécutable. Si le moteur ou l'enregistrement manque, utilisez la réparation du setup de confiance ; ne fabriquez pas les reçus. Voir le [dépannage](troubleshooting.md#content) pour les erreurs réseau, signature et fichiers verrouillés.
