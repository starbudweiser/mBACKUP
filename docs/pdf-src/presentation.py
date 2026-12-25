"""mBACKUP, document « Présentation » (FR | EN)."""
from socle_pdf import *

d = Doc("presentation", ("Présentation", "Overview"), "cover-presentation.jpg")
d.cover(("Des copies miroir et des archives zip planifiées, depuis la barre des menus du Mac.",
         "Scheduled mirror copies and zip archives, from the Mac menu bar."))
d.toc(art="sommaire-presentation.jpg")

d.opener("1", ("Pourquoi mBACKUP", "Why mBACKUP"),
         ("Une sauvegarde faite à la main finit par être oubliée. mBACKUP recopie vos dossiers aux heures que vous avez choisies.",
          "A backup done by hand ends up forgotten. mBACKUP copies your folders at the times you chose."),
         "why.jpg", ("Présentation", "Overview"))

d.add(title(("Présentation", "Overview"), ("Ce que fait mBACKUP", "What mBACKUP does")) +
      cards([("Copie miroir", "Une source recopiée vers un disque ou un partage avec rsync 3, et une deuxième destination si vous voulez.",
              "Mirror copy", "A source copied to a disk or a share with rsync 3, plus a second destination if you want one."),
             ("Archives zip", "Un zip par sous-dossier ou un seul zip, avec des exclusions. Les zip inchangés ne sont pas refaits.",
              "Zip archives", "One zip per subfolder or a single zip, with exclusions. Unchanged zips are not rebuilt."),
             ("Horaires", "Jours et heure par tâche, rattrapage d'une exécution manquée, montage des disques externes et des partages SMB.",
              "Schedules", "Days and time per task, catch-up of a missed run, mounting of external disks and SMB shares."),
             ("Versions", "En option, les fichiers remplacés ou supprimés sont rangés dans un dossier daté. Vous choisissez combien en garder.",
              "Versions", "Optionally, replaced or deleted files are kept in a dated folder. You choose how many to keep."),
             ("Simulation", "La liste des créations, mises à jour et suppressions, avant de toucher à un fichier.",
              "Simulation", "The list of creations, updates and deletions before any file is touched."),
             ("Barre des menus", "Ouverture à la connexion, notification en cas d'erreur, mises à jour signées depuis GitHub.",
              "Menu bar", "Opens at login, notifies on errors, installs signed updates from GitHub.")]),
      ("Présentation", "Overview"))

d.add(title(("Fenêtre", "Window"), ("Tout sur un écran", "Everything on one screen")) +
      shot("principale", ("Les tâches à gauche, les réglages de la tâche choisie à droite. Données de démonstration.",
                          "Tasks on the left, settings of the selected task on the right. Demo data."), width="124mm"),
      ("Présentation", "Overview"))

d.opener("2", ("Comment ça marche", "How it works"),
         ("Quatre gestes, puis l'appli s'en charge.", "Four steps, then the app takes over."),
         "how.jpg", ("Fonctionnement", "How it works"), right=True)

d.add(title(("Fonctionnement", "How it works"), ("En quatre étapes", "In four steps")) +
      steps([("<b>Créer une tâche.</b> Un nom, une source, une destination.", "<b>Create a task.</b> A name, a source, a destination."),
             ("<b>Simuler.</b> Vérifiez ce qui sera copié et supprimé.", "<b>Simulate.</b> Check what will be copied and deleted."),
             ("<b>Planifier.</b> Choisissez les jours et l'heure.", "<b>Schedule.</b> Pick the days and time."),
             ("<b>Contrôler.</b> La pastille de chaque tâche et son journal disent comment s'est passée la dernière exécution.",
              "<b>Check.</b> Each task's dot and log tell you how the last run went.")]) +
      shot("simulation", ("La simulation d'une tâche (données de démonstration).", "A task simulation (demo data)."), width="108mm"),
      ("Fonctionnement", "How it works"))

d.opener("3", ("En bref", "At a glance"),
         ("La fiche technique et les limites.", "The specs and the limits."),
         "brief.jpg", ("En bref", "At a glance"))

d.add(title(("En bref", "At a glance"), ("Fiche technique", "Facts and limits")) +
      table((["Sujet", "Détail"], ["Topic", "Detail"]),
            [(["Version", "1.1.3, licence MIT"], ["Version", "1.1.3, MIT license"]),
             (["Système", "macOS 15 Sequoia ou plus récent, Apple Silicon"], ["System", "macOS 15 Sequoia or later, Apple Silicon"]),
             (["Langues", "Français, anglais, espagnol, italien"], ["Languages", "French, English, Spanish, Italian"]),
             (["Moteurs", "rsync 3.2.3 embarqué (GPL v3), zip du système"], ["Engines", "Bundled rsync 3.2.3 (GPL v3), system zip"])]) +
      h3(("Ce que mBACKUP ne fait pas", "What mBACKUP does not do")) +
      bullets([("Il n'a pas de fonction de restauration : on reprend ses fichiers avec le Finder.", "It has no restore function: you take your files back with the Finder."),
               ("Il ne chiffre ni les copies ni les zip.", "It encrypts neither copies nor zips."),
               ("Sans l'option des versions, un miroir ne garde que l'état de la dernière exécution.", "Without versioned copies, a mirror only keeps the state of the last run."),
               ("Il lance une seule tâche à la fois.", "It runs one task at a time.")]),
      ("En bref", "At a glance"))

d.chapter("4", ("Licence et soutien", "License and support"))
d.add(title(("Licence et soutien", "License and support"), ("Libre et gratuit", "Free and open source")) +
      identity("mBACKUP fait partie du DESKTOP MAC TOOLKIT.", "mBACKUP is part of the DESKTOP MAC TOOLKIT.") +
      text(["mBACKUP est publié sous <b>licence MIT</b>, en l'état et sans garantie. Le code source est sur <b>github.com/starbudweiser/mBACKUP</b>.",
            "Inspiré de Get Backup Pro, sans lien avec BeLight Software."],
           ["mBACKUP is released under the <b>MIT license</b>, as is and without warranty. Source code is at <b>github.com/starbudweiser/mBACKUP</b>.",
            "Inspired by Get Backup Pro, not affiliated with BeLight Software."], tags=True) +
      note(("<b>Soutenir le projet</b> : facultatif, aucune fonction bloquée. github.com/sponsors/starbudweiser.",
            "<b>Support the project</b>: optional, no feature locked. github.com/sponsors/starbudweiser.")),
      ("Licence", "License"))
