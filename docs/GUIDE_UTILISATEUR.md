# mBACKUP : guide utilisateur

Version 1.1.3 · macOS 15 ou plus récent (Apple Silicon) · DESKTOP MAC TOOLKIT

mBACKUP copie vos dossiers aux heures que vous choisissez, en miroir ou en archives zip. L'appli vit dans la barre des menus. Elle existe en français, anglais, espagnol et italien et suit la langue du Mac.

## Installer

1. Téléchargez la [dernière version notarisée](https://github.com/starbudweiser/mBACKUP/releases/latest).
2. Décompressez-la et placez `mBACKUP.app` dans Applications.
3. Ouvrez l'appli. Son icône apparaît dans la barre des menus. Au premier lancement, elle s'inscrit pour s'ouvrir à la connexion.

Le menu permet de lancer une tâche, de les lancer toutes, d'ouvrir la fenêtre ou les réglages et de quitter. Pendant une sauvegarde, l'icône devient orange et tourne.

![Fenêtre principale](img/principale-fr.png)

## Créer une tâche

1. Cliquez sur **Nouvelle tâche** et donnez-lui un nom.
2. Choisissez **Copie miroir** ou **Archives zip**.
3. Choisissez la source et la destination avec **Choisir…**
4. Cochez les jours et réglez l'heure (par défaut chaque jour à 3 h).
5. Cliquez sur **SIMULER** avant le premier lancement.

**Supprimer la tâche** la retire de mBACKUP sans toucher à vos fichiers ni à leurs copies.

## Copie miroir

| Option | Effet |
| --- | --- |
| Miroir : supprimer à la destination… | Supprime ce qui n'existe plus à la source. Cochée par défaut. |
| Ignorer les fichiers invisibles | Écarte les noms qui commencent par un point. |
| Droits administrateur | Pour les fichiers d'autres utilisateurs. Mot de passe à saisir dans les réglages. |
| Garder des copies versionnées | Range les fichiers remplacés ou supprimés dans un dossier daté (1 à 100 versions, 10 par défaut). |
| Exclusions | Motifs rsync, un par ligne : `.DS_Store`, `node_modules/`, `*.tmp`. |
| Deuxième destination | La même source est copiée aussi ailleurs. Chaque destination est traitée même si l'autre échoue. |
| Monter ce volume s'il est absent | Monte le disque externe ou le partage SMB au moment de la tâche. |

### Ce que le miroir supprime

- Les fichiers absents de la source.
- Les fichiers visés par une exclusion, ou invisibles quand l'option les ignore, s'ils sont déjà à la destination.
- Les suppressions ont lieu avant la copie, même si des erreurs de lecture surviennent.
- Un fichier plus récent à la destination qu'à la source est conservé et n'est pas remplacé.

Donnez à chaque tâche un dossier de destination à elle, et simulez après tout changement de source ou d'exclusion.

### Copies versionnées

Les anciens fichiers vont dans `mBACKUP versions/<nom de la tâche>/<date>`, à côté de la destination. **Afficher les versions** ouvre ce dossier. Choisissez comme destination un dossier du disque et non sa racine, pour que ce dossier voisin reste sur le même disque.

## Archives zip

![Tâche d'archives](img/archives-fr.png)

- Un zip par sous-dossier visible de la source, ou un seul zip pour tout le dossier.
- Possibilité de se limiter à certains sous-dossiers.
- Exclusions par nom (jokers `*` et `?`) ; un bouton ajoute les filtres de développement.
- Un zip n'est refait que si le contenu a changé. L'ancien reste en place tant que le nouveau n'est pas entièrement copié.
- Si un sous-dossier disparaît de la source, son zip reste à la destination.

## Simuler, lancer, planifier

**SIMULER** liste les créations, mises à jour et suppressions sans modifier de fichier. **LANCER** exécute la tâche. Les tâches passent une par une et **ARRÊTER** interrompt celle qui tourne ou la retire de la file.

![Simulation](img/simulation-fr.png)

Une tâche part aux jours et à l'heure choisis tant que mBACKUP est ouvert. Avec **Rattraper une exécution manquée**, elle part dès que possible si le Mac était éteint ou le disque absent. Un volume introuvable est alors réessayé toutes les 10 minutes. Quitter l'appli arrête la sauvegarde en cours ; une tâche planifiée avec rattrapage repart au lancement suivant.

## Restaurer

La copie est faite de fichiers ordinaires : reprenez-les avec le Finder. L'appli n'a pas de fonction de restauration. Elle ne chiffre ni les copies ni les zip.

## Réglages

![Réglages](img/reglages-fr.png)

- **Ouvrir à la connexion** : nécessaire aux horaires.
- **Notifier seulement les erreurs** : cochée par défaut. Décochée, les réussites planifiées sont aussi notifiées.
- **Mot de passe administrateur** : testé avec sudo puis rangé dans le Trousseau.
- **Mises à jour** : recherche quotidienne sur GitHub, signature vérifiée, installation hors sauvegarde.

Si des dossiers protégés échouent (iCloud Drive, Bibliothèque), accordez à mBACKUP l'accès complet au disque dans Réglages Système, Confidentialité et sécurité.

## Dépannage

| État | Signification |
| --- | --- |
| Réussie | Tout s'est bien passé. |
| Avec avertissements | Transfert partiel ou fichiers disparus pendant la copie. |
| Échec | rsync ou zip a signalé une erreur. |
| Ignorée | Volume ou dossier introuvable, mot de passe absent, destination occupée ou arrêt demandé. |

**Ouvrir le journal** affiche le détail. Les 150 journaux les plus récents sont gardés dans `~/Library/Application Support/mBACKUP/Logs`.

## Licence et soutien

Licence MIT, sans garantie. rsync 3.2.3 (GNU GPL v3) est embarqué sans modification. Inspiré de Get Backup Pro, sans lien avec BeLight Software. Problèmes : [GitHub Issues](https://github.com/starbudweiser/mBACKUP/issues). Soutien facultatif : [GitHub Sponsors](https://github.com/sponsors/starbudweiser).
