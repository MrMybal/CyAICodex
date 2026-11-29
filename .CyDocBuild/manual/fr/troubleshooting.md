---
id: troubleshooting
title: Dépannage
description: Résoudre les problèmes de connexion, modèle, image et démarrage.
section: Assistance
order: 16
revision: 4
sourceRevision: 4
kind: guide
previous: ""
next: ""
---

## Dépannage {#content}

Dépliez le symptôme correspondant, effectuez la vérification, puis réessayez l’action initiale. Gardez la bibliothèque et ses sauvegardes pendant le diagnostic.

## L’application ne s’ouvre pas {#startup}

```details
{"title": "Page inaccessible", "body": "**Vérifier :** Serveur arrêté, machine en veille ou port 8765 occupé ?\n\n**Agir :** Démarrez CyAICodex depuis son lanceur ou l’icône. Réveillez la machine ; vérifiez le port de l’instance prévue.\n\n**Résultat attendu :** Bibliothèque s’ouvre dans le navigateur."}
```

```details
{"title": "« Rouvrir depuis l’icône »", "body": "**Vérifier :** La session d’administration est-elle établie ?\n\n**Agir :** Utilisez le raccourci ou l’icône de notification. Ne partagez pas le lien temporaire.\n\n**Résultat attendu :** L’interface autorise les opérations d’administration."}
```

```details
{"title": "Pas de lancement avant connexion", "body": "**Vérifier :** Le démarrage est-il activé pour la session utilisateur ?\n\n**Agir :** Ouvrez une session, puis consultez [Windows](doc:windows#content) ou [Linux](doc:linux#startup).\n\n**Résultat attendu :** Le serveur démarre après connexion ; il ne s’agit pas d’un service avant connexion."}
```

## Le client ne voit pas les outils {#connection}

```details
{"title": "Configuré mais outils absents", "body": "**Vérifier :** Le client a-t-il rechargé la configuration ?\n\n**Agir :** Reconnectez MCP ou redémarrez le client, puis **Tester seulement** dans [Connexions](doc:mcp#content).\n\n**Résultat attendu :** Le test réussit et le client liste les outils."}
```

```details
{"title": "Jeton absent, refusé ou révoqué", "body": "**Vérifier :** Utilisez-vous la connexion prévue ?\n\n**Agir :** Reconfigurez cette connexion et reconnectez le client. Ne collez aucun jeton dans une conversation d’assistance.\n\n**Résultat attendu :** `get_context` répond avec la portée attendue."}
```

## Une Skill ou une image manque {#missing-resource}

1. Dans l’application, vérifiez que la fiche est **Publiée**. Les brouillons et archives sont exclus de MCP.
2. Comparez la portée de la fiche au contexte de la connexion avec `get_context`. Vérifiez le projet, son type et **Inclure les globaux**.
3. Effacez les filtres de catégorie et de recherche, puis recherchez quelques mots du titre. Ouvrez la fiche trouvée.

**Résultat attendu :** `get_skill` ou `get_image` retourne la fiche voulue. Un résultat vide avec un contexte valide n’indique pas forcément une panne du serveur. Voir [portées](doc:projects#content) et [recherche](doc:search#content).

## Un enregistrement est en conflit {#save-conflict}

Une autre session a modifié la fiche. Conservez vos changements à part, rechargez la version courante et comparez avant d’enregistrer. Une écriture MCP reprend le `expected_version` de la dernière lecture. **Résultat attendu :** la nouvelle révision contient les changements relus et l’historique précédent reste accessible. Voir [historique](doc:history#content).

## L’assistant ou une image échoue {#assistant}

```details
{"title": "Client local non détecté", "body": "**Vérifier et agir :** Vérifiez installation et connexion native, puis indiquez le chemin de l’exécutable. Application graphique et CLI peuvent être distincts.\n\n**Résultat attendu :** Le connecteur est détecté et une demande texte réussit."}
```

```details
{"title": "Aucun modèle Ollama", "body": "**Vérifier et agir :** Démarrez Ollama, installez un modèle séparément, puis vérifiez et sélectionnez-le dans CyAICodex.\n\n**Résultat attendu :** Le modèle est proposé et répond."}
```

```details
{"title": "Image refusée", "body": "**Vérifier et agir :** Vérifiez le format et les limites des [images](doc:images#content), puis la vision de l’adaptateur et du modèle dans les [fournisseurs](doc:providers#content).\n\n**Résultat attendu :** L’import ou l’analyse de l’image réussit."}
```

```details
{"title": "Clé API inaccessible sous Linux", "body": "**Vérifier et agir :** Déverrouillez le trousseau Secret Service de la session. Une clé chiffrée sous Windows doit être ressaisie sous Linux.\n\n**Résultat attendu :** Le fournisseur peut utiliser les identifiants configurés."}
```

## Une mise à jour échoue {#updates}

Conservez le code moteur et l’erreur de CyInstaller. Une erreur de vérification ne signifie pas que la version est à jour.

```details
{"title": "Code 5", "body": "**Vérifier et agir :** Vérifiez réseau et disponibilité de la release publique, puis relancez la vérification.\n\n**Résultat attendu :** Les métadonnées de mise à jour sont obtenues."}
```

```details
{"title": "Code 4", "body": "**Vérifier et agir :** Vérifiez la provenance du paquet ; retéléchargez depuis la release de confiance. Ne contournez pas signature ou intégrité.\n\n**Résultat attendu :** Le paquet passe les vérifications."}
```

```details
{"title": "Code 7", "body": "**Vérifier et agir :** Enregistrez puis fermez les clients qui maintiennent des fichiers ouverts avant de réessayer.\n\n**Résultat attendu :** Le moteur peut remplacer les fichiers."}
```

```details
{"title": "Code 10", "body": "**Vérifier et agir :** Laissez l’opération active se terminer, puis réessayez.\n\n**Résultat attendu :** Le moteur accepte la nouvelle opération."}
```

Si moteur ou enregistrement d’installation manquent, utilisez la réparation de l’installateur de confiance. Voir [mises à jour et retour arrière](doc:updates#content) et [sauvegarde](doc:backup#full-backup).

## Le manuel ou ses images ne s’affichent pas {#manual}

Ouvrez `Documentation/Documentation.html` en conservant **tout** `Documentation/DocData` à côté. Un HTML isolé ne suffit pas. Réparez ou réinstallez si des fichiers manquent. **Résultat attendu :** pages, recherche et images fonctionnent sans serveur ni Internet. Les liens d’aide dans l’application nécessitent son serveur pour lancer le navigateur ; le manuel déjà ouvert reste autonome.

Si favoris ou notes ne persistent pas, vérifiez que le navigateur autorise le stockage des fichiers locaux et gardez le manuel au même emplacement. Voir les [commandes de lecture](doc:language#reader).

## Préparer une demande d’assistance {#support}

Indiquez la version, le système, le client, l’étape en échec et le résultat attendu. Le journal rotatif `cyaicodex.log` est dans le dossier de données ; `installation.log` se trouve à côté de ce dossier. Les anciennes versions peuvent utiliser `methodes.log`. Transmettez seulement l’extrait utile expurgé, sans bibliothèque complète, identifiants, liens de lancement ou jetons.
