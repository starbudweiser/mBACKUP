"""mBACKUP, document « Guide de l'utilisateur » (FR | EN)."""
from socle_pdf import *

d = Doc("guide", ("Guide de l'utilisateur", "User guide"), "cover-guide.jpg")
d.cover(("Créer des tâches de sauvegarde, les planifier et savoir ce qu'elles suppriment.",
         "Create backup tasks, schedule them and know what they delete."))
d.toc(art="sommaire-guide.jpg")

# 1 -------------------------------------------------------------------------------------------------------------------------------
d.opener("1", ("Prise en main", "Getting started"),
         ("mBACKUP vit dans la barre des menus et lance vos sauvegardes aux heures choisies.",
          "mBACKUP lives in the menu bar and runs your backups at the times you choose."),
         "start.jpg", ("Démarrer", "Start"))

d.add(title(("Démarrer", "Start"), ("Installer et ouvrir", "Install and open")) +
      steps([("Téléchargez la dernière version notarisée sur github.com/starbudweiser/mBACKUP (macOS 15 ou plus récent, Apple Silicon).",
              "Download the latest notarized release from github.com/starbudweiser/mBACKUP (macOS 15 or later, Apple Silicon)."),
             ("Décompressez l'archive et placez <b>mBACKUP.app</b> dans Applications.",
              "Unzip it and move <b>mBACKUP.app</b> to your Applications folder."),
             ("Ouvrez l'appli. Son icône (deux flèches en cercle) apparaît dans la barre des menus. Au premier lancement, elle s'inscrit pour s'ouvrir à la connexion.",
              "Open the app. Its icon (two arrows in a circle) appears in the menu bar. On first launch it registers to open at login.")]) +
      h3(("Le menu de la barre", "The menu bar menu")) +
      table((["Élément", "Effet"], ["Item", "What it does"]),
            [(["Une tâche", "Affiche son état et la lance au clic"], ["A task", "Shows its status and runs it when clicked"]),
             (["Tout lancer", "Met en file toutes les tâches activées"], ["Run all", "Queues every enabled task"]),
             (["Ouvrir mBACKUP", "Ouvre la fenêtre principale"], ["Open mBACKUP", "Opens the main window"]),
             (["Réglages…", "Ouvre la fenêtre et les réglages"], ["Settings…", "Opens the window and the settings"]),
             (["À propos, Quitter", "Version et licence ; fermeture (⌘Q)"], ["About, Quit", "Version and license; quit (⌘Q)"])]) +
      note(("Pendant une sauvegarde, l'icône devient orange et tourne.", "While a backup runs, the icon turns orange and spins.")),
      ("Démarrer", "Start"))


def reperes(nom, marks, items, largeur="112mm"):
    f, e = legend(items)
    un = lambda l, leg: f'<div style="width:{largeur};margin:0 auto">{marked(lang_file(nom, l), marks)}</div><div style="margin-top:8px">{leg}</div>'
    return bi2(un("fr", f), un("en", e))


d.add(title(("Fenêtre", "Window"), ("La fenêtre principale", "The main window")) +
      reperes("principale", [(20, 11), (73, 9), (95, 16), (58, 41), (95, 54), (58, 83)],
              [("Liste des tâches, avec une pastille d'état et la prochaine échéance.", "Task list, with a status dot and the next run."),
               ("<b>SIMULER</b> annonce les changements, <b>LANCER</b> exécute la tâche.", "<b>SIMULATE</b> previews the changes, <b>RUN</b> performs the task."),
               ("Source, destination et deuxième destination facultative.", "Source, destination and optional second destination."),
               ("Jours, heure et rattrapage.", "Days, time and catch-up."),
               ("Options de la copie.", "Copy options."),
               ("Résultat de la dernière exécution et accès au journal.", "Result of the last run and access to its log.")]),
      ("Démarrer", "Start"))

# 2 -------------------------------------------------------------------------------------------------------------------------------
d.opener("2", ("Les tâches", "Tasks"),
         ("Une tâche réunit une source, une destination, un horaire et des options.",
          "A task holds a source, a destination, a schedule and options."),
         "taches.jpg", ("Tâches", "Tasks"), right=True)

d.add(title(("Créer", "Create"), ("Votre première tâche", "Your first task")) +
      bi2(f'<div class="shot" style="width:105mm;margin:2px auto 8px">{img(lang_file("accueil", "fr"))}</div>',
          f'<div class="shot" style="width:105mm;margin:2px auto 8px">{img(lang_file("accueil", "en"))}</div>') +
      steps([("Cliquez sur <b>Nouvelle tâche</b> et donnez-lui un nom.", "Click <b>New task</b> and name it."),
             ("Choisissez le type : <b>Copie miroir</b> ou <b>Archives zip</b>.", "Pick the type: <b>Mirror copy</b> or <b>Zip archives</b>."),
             ("Choisissez la source et la destination avec <b>Choisir…</b>", "Choose the source and destination with <b>Choose…</b>"),
             ("Cochez les jours et réglez l'heure. Une tâche neuve est prévue chaque jour à 3 h.", "Tick the days and set the time. A new task is set to every day at 3 am."),
             ("Cliquez sur <b>SIMULER</b> avant le premier lancement.", "Click <b>SIMULATE</b> before the first run.")]) +
      note(("<b>Supprimer la tâche</b> la retire de mBACKUP. Vos fichiers et leurs copies restent en place.",
            "<b>Delete task</b> removes it from mBACKUP. Your files and their copies stay where they are.")),
      ("Tâches", "Tasks"))

d.add(title(("Copie miroir", "Mirror copy"), ("Les options", "The options")) +
      table((["Option", "Effet"], ["Option", "Effect"]),
            [(["Miroir : supprimer…", "Supprime à la destination ce qui n'existe plus à la source. Cochée par défaut."], ["Mirror: delete…", "Deletes from the destination whatever no longer exists at the source. On by default."]),
             (["Ignorer les fichiers invisibles", "Écarte les fichiers et dossiers dont le nom commence par un point."], ["Skip invisible files", "Leaves out files and folders whose name starts with a dot."]),
             (["Droits administrateur", "Pour les fichiers d'autres utilisateurs. Le mot de passe se saisit dans les réglages."], ["Administrator rights", "For files owned by other users. The password is entered in Settings."]),
             (["Copies versionnées", "Range les fichiers remplacés ou supprimés dans un dossier daté. De 1 à 100 versions, 10 par défaut."], ["Versioned copies", "Moves replaced or deleted files to a dated folder. 1 to 100 versions, 10 by default."]),
             (["Exclusions", "Motifs rsync, un par ligne, par exemple .DS_Store, node_modules/ ou *.tmp."], ["Exclusions", "rsync patterns, one per line, such as .DS_Store, node_modules/ or *.tmp."]),
             (["Deuxième destination", "La même source est copiée aussi ailleurs. Chaque destination est traitée même si l'autre échoue."], ["Second destination", "The same source is also copied elsewhere. Each destination is processed even if the other one fails."]),
             (["Monter ce volume", "Monte le disque externe ou le partage SMB s'il est absent au moment de la tâche."], ["Mount this volume", "Mounts the external disk or SMB share if it is missing when the task starts."])]) +
      note(("Les liens symboliques et les attributs étendus sont conservés. La copie ne traverse pas les autres volumes montés à l'intérieur de la source.",
            "Symbolic links and extended attributes are preserved. The copy does not cross into other volumes mounted inside the source.")),
      ("Tâches", "Tasks"))

d.add(title(("Archives zip", "Zip archives"), ("Des zip à la place d'une copie", "Zips instead of a copy")) +
      shot("archives", ("Une tâche d'archives, avec les filtres de développement ajoutés aux exclusions.", "An archive task, with the development filters added to the exclusions."), width="104mm") +
      bullets([("Un zip par sous-dossier visible de la source, ou un seul zip pour tout le dossier.", "One zip per visible subfolder of the source, or a single zip of the whole folder."),
               ("Vous pouvez limiter l'archivage à certains sous-dossiers.", "You can limit archiving to chosen subfolders."),
               ("Un zip n'est refait que si le contenu a changé. L'ancien reste en place tant que le nouveau n'est pas entièrement copié.", "A zip is rebuilt only if the content changed. The old one stays until the new one is fully copied."),
               ("Si un sous-dossier disparaît de la source, son zip reste à la destination.", "If a subfolder disappears from the source, its zip stays at the destination.")]),
      ("Tâches", "Tasks"))

d.add(title(("Exécuter", "Run"), ("Simuler, lancer, arrêter", "Simulate, run, stop")) +
      shot("simulation", ("La simulation liste les créations, mises à jour et suppressions. Aucun fichier n'est modifié.", "The simulation lists what would be created, updated and deleted. No file is modified."), width="112mm") +
      bullets([("Les tâches passent une par une. Une tâche en file affiche <b>ARRÊTER</b>.", "Tasks run one at a time. A queued task shows <b>STOP</b>."),
               ("La liste de la tâche en cours indique son avancement en pourcentage.", "The list shows the progress of the running task as a percentage."),
               ("Quitter l'appli arrête la sauvegarde en cours. Une tâche planifiée avec rattrapage repart au lancement suivant.", "Quitting the app stops the running backup. A scheduled task with catch-up on runs again at the next launch."),
               ("Une destination déjà utilisée par une autre sauvegarde est réessayée 10 minutes plus tard.", "A destination already used by another backup is retried 10 minutes later.")]),
      ("Tâches", "Tasks"))

d.add(title(("Planification", "Schedule"), ("Quand la tâche part", "When a task starts")) +
      bi2(f'<div class="shot" style="width:112mm;margin:2px auto 8px">{img(lang_file("encours", "fr"))}</div>',
          f'<div class="shot" style="width:112mm;margin:2px auto 8px">{img(lang_file("encours", "en"))}</div>') +
      bullets([("La tâche part aux jours et à l'heure choisis, tant que mBACKUP est ouvert.", "A task starts on the chosen days and time, as long as mBACKUP is open."),
               ("<b>Rattraper une exécution manquée</b> la lance dès que possible si le Mac était éteint ou le disque absent.", "<b>Catch up a missed run</b> starts it as soon as possible if the Mac was off or the disk missing."),
               ("Volume introuvable : la tâche est ignorée puis, avec le rattrapage, réessayée toutes les 10 minutes.", "Volume not found: the task is skipped and, with catch-up on, retried every 10 minutes.")]),
      ("Tâches", "Tasks"))

# 3 -------------------------------------------------------------------------------------------------------------------------------
d.opener("3", ("Protéger vos fichiers", "Protecting your files"),
         ("Un miroir supprime des fichiers. Voici lesquels, et comment garder les anciens.",
          "A mirror deletes files. Here is which ones, and how to keep the old ones."),
         "securite.jpg", ("Sécurité", "Safety"))

d.add(title(("Sécurité", "Safety"), ("Ce que le miroir supprime", "What the mirror deletes")) +
      table((["Situation", "À la destination"], ["Situation", "At the destination"]),
            [(["Fichier absent de la source", "Supprimé"], ["File gone from the source", "Deleted"]),
             (["Fichier visé par une exclusion", "Supprimé s'il s'y trouve déjà"], ["File matching an exclusion", "Deleted if already there"]),
             (["Fichier invisible, option d'ignorance cochée", "Supprimé s'il s'y trouve déjà"], ["Invisible file, skip option on", "Deleted if already there"]),
             (["Fichier plus récent qu'à la source", "Conservé tel quel, il n'est pas remplacé"], ["File newer than at the source", "Kept as is, not overwritten"]),
             (["Option miroir décochée", "Rien n'est supprimé"], ["Mirror option off", "Nothing is deleted"])]) +
      note(("Les suppressions ont lieu avant la copie, même si des erreurs de lecture surviennent. Donnez à chaque tâche un dossier de destination à elle et simulez après tout changement de source ou d'exclusion.",
            "Deletions happen before the copy, even when read errors occur. Give each task its own destination folder and simulate after any change to the source or exclusions.")) +
      h3(("Copies versionnées", "Versioned copies")) +
      text("Avec l'option, les fichiers remplacés ou supprimés vont dans <code>mBACKUP versions</code>, puis un dossier au nom de la tâche et un sous-dossier daté, à côté de la destination. Le bouton <b>Afficher les versions</b> l'ouvre. Choisissez comme destination un dossier du disque et non sa racine, pour que ce dossier voisin reste sur le même disque.",
           "With this option, replaced or deleted files go to <code>mBACKUP versions</code>, then a folder named after the task and a dated subfolder, next to the destination. <b>Show versions</b> opens it. Pick a folder on the disk as destination rather than its root, so that this neighbouring folder stays on the same disk.") +
      h3(("Restaurer", "Restoring")) +
      text("La copie est faite de fichiers ordinaires : reprenez-les avec le Finder. L'appli n'a pas de fonction de restauration.",
           "The copy is made of ordinary files: take them back with the Finder. The app has no restore function."),
      ("Sécurité", "Safety"))

# 4 -------------------------------------------------------------------------------------------------------------------------------
d.opener("4", ("Réglages et dépannage", "Settings and troubleshooting"),
         ("La roue en haut à droite ouvre les réglages.", "The gear at the top right opens the settings."),
         "reglages.jpg", ("Réglages", "Settings"), right=True)

d.add(title(("Réglages", "Settings"), ("Ouverture, mot de passe, mises à jour", "Login, password, updates")) +
      shot_side("reglages",
                "<p><b>Ouvrir à la connexion.</b> Nécessaire aux horaires.</p><p><b>Notifier seulement les erreurs.</b> Cochée par défaut. Décochée, les réussites planifiées sont aussi notifiées.</p><p><b>Mot de passe administrateur.</b> Testé avec sudo puis rangé dans le Trousseau. S'il est refusé, <b>Enregistrer sans tester</b> apparaît.</p><p><b>Mises à jour.</b> Recherche quotidienne sur GitHub, signature vérifiée, installation hors sauvegarde.</p>",
                "<p><b>Open at login.</b> Needed for schedules.</p><p><b>Notify errors only.</b> On by default. Off, scheduled successes are notified too.</p><p><b>Administrator password.</b> Tested with sudo, then stored in the Keychain. If it is rejected, <b>Save without testing</b> appears.</p><p><b>Updates.</b> Daily check on GitHub, signature verified, installed only when no backup runs.</p>", width="56mm") +
      note(("Si des dossiers protégés échouent (iCloud Drive, Bibliothèque), accordez à mBACKUP l'accès complet au disque dans Réglages Système, Confidentialité et sécurité.",
            "If protected folders fail (iCloud Drive, Library), grant mBACKUP Full Disk Access in System Settings, Privacy and Security.")),
      ("Réglages", "Settings"))

d.add(title(("Dépannage", "Troubleshooting"), ("Lire l'état d'une tâche", "Reading a task's status")) +
      table((["État", "Ce qu'il veut dire"], ["Status", "Meaning"]),
            [(["Réussie (vert)", "Tout s'est bien passé."], ["Succeeded (green)", "Everything went well."]),
             (["Avec avertissements (orange)", "Transfert partiel ou fichiers disparus pendant la copie. Ouvrez le journal."], ["With warnings (orange)", "Partial transfer, or files vanished during the copy. Open the log."]),
             (["Échec (rouge)", "rsync ou zip a signalé une erreur. Ouvrez le journal."], ["Failed (red)", "rsync or zip reported an error. Open the log."]),
             (["Ignorée", "Volume ou dossier introuvable, mot de passe absent, destination occupée ou arrêt demandé."], ["Skipped", "Missing volume or folder, missing password, busy destination or stop requested."]),
             (["Jamais lancée, Désactivée", "Aucune exécution, ou tâche décochée."], ["Never run, Disabled", "No run yet, or task switched off."])]) +
      h3(("Journaux", "Logs")) +
      text("<b>Ouvrir le journal</b>, dans la carte Dernière exécution, affiche le détail. Les 150 journaux les plus récents sont gardés dans <code>~/Library/Application Support/mBACKUP/Logs</code>.",
           "<b>Open log</b>, in the Last run card, shows the details. The 150 most recent logs are kept in <code>~/Library/Application Support/mBACKUP/Logs</code>."),
      ("Dépannage", "Troubleshooting"))

d.chapter("5", ("Licence et soutien", "License and support"))
d.add(title(("Licence et soutien", "License and support"), ("Libre et gratuit", "Free and open source")) +
      identity("mBACKUP fait partie du DESKTOP MAC TOOLKIT.", "mBACKUP is part of the DESKTOP MAC TOOLKIT.") +
      text(["mBACKUP est publié sous <b>licence MIT</b>, en l'état et sans garantie. Vérifiez vos copies avant de vous y fier.",
            "Il embarque rsync 3.2.3, un logiciel libre sous GNU GPL v3, non modifié. Inspiré de Get Backup Pro, sans lien avec BeLight Software.",
            "Signaler un problème : github.com/starbudweiser/mBACKUP/issues. Soutenir le projet, sans contrepartie : github.com/sponsors/starbudweiser."],
           ["mBACKUP is released under the <b>MIT license</b>, as is and without warranty. Check your copies before relying on them.",
            "It ships rsync 3.2.3, free software under the GNU GPL v3, unmodified. Inspired by Get Backup Pro, not affiliated with BeLight Software.",
            "Report a problem: github.com/starbudweiser/mBACKUP/issues. Support the project, nothing expected in return: github.com/sponsors/starbudweiser."]),
      ("Licence", "License"))
