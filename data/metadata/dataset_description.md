# dataset_description

## Dataset principal
- Fichier principal : `all_can_logs_clean.csv`
- Véhicule : nissan_leaf_eplus
- Sources intégrées : EV-CANeplus2.log, EV-CANeplus3.log, EV-CANepluseco.log
- Nombre total de trames : 88462
- Nombre d'IDs uniques : 41
- Labels présents : eco, unknown

## Format standard retenu
- `timestamp` : horodatage de la trame
- `can_id` : identifiant CAN
- `dlc` : longueur des données
- `data` : octets de données sous forme texte
- `vehicle` : véhicule associé
- `source_file` : fichier d'origine
- `label` : étiquette de trafic
- `raw_line` : ligne brute d'origine

## Qualité et usage du dataset
- Le dataset est nettoyé, fusionné et prêt pour la phase de lecture/exploration.
- Il servira de base pour la lecture des trames, le filtrage par ID, le résumé statistique et le début du décodage CAN.
- Les fichiers DBC associés sont rangés séparément dans `config/dbc/nissan_leaf/` pour la phase de décodage.

## IDs les plus fréquents à étudier en priorité
- `0x000001cb` : 6497 occurrences
- `0x0000011a` : 6495 occurrences
- `0x00000120` : 6495 occurrences
- `0x000001da` : 6494 occurrences
- `0x000001d4` : 6493 occurrences

## Livrables de fin de phase dataset
- Logs bruts rangés dans `data/raw_logs/nissan_leaf/`
- Fichiers DBC rangés dans `config/dbc/nissan_leaf/`
- Fichiers nettoyés individuels
- Dataset fusionné `all_can_logs_clean.csv`
- Résumé des IDs `id_summary.csv`
- Note d'inventaire `log_inventory.md`

## Prochaine étape
- Développer le premier module de la plateforme pour charger `all_can_logs_clean.csv`, afficher les premières lignes, filtrer par ID et préparer le décodage.
## Les 5 IDs sont :

- 0x000001cb
- 0x0000011a
- 0x00000120
- 0x000001da 
- 0x000001d4