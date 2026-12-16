# Mémoire de la recherche (à lire en premier, avant METHODE.md)

Ce fichier garde les consignes de Yasin et les règles de l'IUT. La tâche quotidienne le lit à chaque lancement. Quand Yasin donne une précision dans sa discussion avec Claude, elle est ajoutée ici, avec la date. En cas de contradiction, la consigne la plus récente de ce fichier l'emporte sur METHODE.md.

## Principes de Yasin
- La qualité avant la quantité : mieux vaut une seule candidature vraiment adaptée que plusieurs moyennes. Un jour sans bonne piste, ne rien envoyer, c'est normal.
- Cibler des offres où il a de vraies chances d'être pris : niveau Bac+2/3 ou BUT accepté, missions proches de ses compétences, offre récente, entreprise qui accueille déjà des stagiaires ou des alternants.
- Grandes entreprises et entreprises privées (grands groupes et PME), plus de mairies ni de collectivités.
- Garder le même fonctionnement : une page dédiée par candidature dans `candidature/<slug>/` du portfolio, une lettre PDF, une ligne dans le Google Sheets, un brouillon Gmail (jamais d'envoi), et pour les formulaires, le lien et le texte à coller.
- Yasin relit et envoie lui-même, remplit les formulaires, appelle et se déplace lui-même.

## Règles de l'IUT (note « Situations professionnelles », département informatique, IUT de Marne-la-Vallée)
### Stage BUT2 (S4)
- Durée : 8 semaines minimum (280 heures minimum). Début à partir des vacances d'avril, fin au plus tard le 31 août.
- Il est fortement recommandé que le stage soit en lien avec le parcours développement. Missions acceptées : conception et développement d'applications, conception et développement de sites web, maintenance et tests de logiciels, support aux utilisateurs et conduite du changement, gestion et administration des données, installation, paramétrage et développement sur progiciel, assistance à la direction de projet informatique, migration informatique, administration de systèmes et réseaux.
- Donc : priorité aux stages avec du développement (applications, web, tests, data, scripts, outils internes), puis support, systèmes et réseaux.
### BUT3 (stage ou alternance)
- Stage BUT3 : 12 semaines minimum (420 heures), toujours gratifié. L'alternance suit le planning annuel de l'IUT.
- Le stage ou l'apprentissage de 3e année doit OBLIGATOIREMENT être en lien avec le parcours développement : élaborer, faire évoluer ou maintenir une application, améliorer les performances, limiter l'impact environnemental d'une application, mettre en place des applications adaptées, lancer un nouveau projet, tests automatisés et intégration continue.
- Donc : pour l'alternance BUT3, ne retenir que des postes de développeur (web, logiciel, applications, data avec développement, DevOps orienté développement). Pas de poste purement réseau, support ou technicien.
- Rythme de l'alternance : selon le planning annuel fixé par l'IUT (le site de l'IUT indique une semaine à l'IUT, une semaine en entreprise). Contrat d'apprentissage, CFA partenaire : CFA Descartes.
- Piste utile : une entreprise qui prend Yasin en stage BUT2 peut ensuite le prendre en alternance BUT3 (l'IUT accepte de proposer une période d'essai l'été avant l'apprentissage). Signaler ces entreprises en priorité.
### Conditions à vérifier avant de retenir une offre
- Le tuteur en entreprise doit être un informaticien qui justifie de 2 ans d'expérience professionnelle en informatique (guide du 08/12/2026). Écarter les structures sans service ou personne informatique.
- Télétravail complet : possible seulement sous conditions (annexe 2 du guide remplie par le tuteur) et fortement déconseillé par le département. Donc écarter les offres en full remote, le télétravail partiel est accepté s'il est inscrit dans la convention.
- Au-delà de 308 heures (44 jours), le stage doit être gratifié au minimum légal (4,50 € net par heure en 2026, environ 630 € pour 20 jours). Un stage non payé de plus de 308 heures est illégal, même découpé en plusieurs périodes : écarter un stage non rémunéré de plus de 2 mois.
- Durée hebdomadaire : 35 heures maximum (39 heures si la convention collective le permet).
- Convention sur ESUP-Stage (esup-stage.univ-eiffel.fr), enseignant référent à indiquer : Thomas Fressin (responsable des stages). Aucun début de stage sans convention signée par toutes les parties. Faire valider la convention au plus tard 3 semaines avant le début (le circuit de signature dure en moyenne 7 jours ouvrés).
- Côté entreprise, la convention est signée par le tuteur ET par un représentant légal (dirigeant ou RH), deux personnes différentes (sauf micro-entreprise). L'IUT préfère son propre modèle de convention.
- Informations à demander à l'entreprise retenue (annexe 1 du guide) : raison sociale, statut juridique, effectif, SIRET, adresse du siège, téléphone, code APE ; nom, adresse et téléphone du service d'accueil ; nom, fonction, téléphone et email du tuteur ; sujet du stage (200 caractères), tâches (1000 caractères), compétences à acquérir (500 caractères), dates, gratification, congés, journée de solidarité, télétravail, confidentialité ; nom, fonction, téléphone et email du signataire.
- Stage à l'étranger (ex. piste Tunisie) : uniquement en zone verte ou jaune de France Diplomatie, formulaire préalable au départ (annexe 3), gratification non obligatoire si la structure n'a pas son siège en France.
- Les conventions se créent surtout de février à juin (pic en mars et avril) : les offres de stage courtes arrivent surtout entre janvier et mars. Le guide conseille de prospecter un grand nombre d'entreprises dès le départ.
- La date exacte du début des vacances d'avril 2027 n'est donnée ni dans la note ni dans le guide du 08/12/2026 : ne jamais inventer de jour précis dans un mail, écrire « à partir des vacances universitaires d'avril 2027 ».

## Fonctionnement sans validation (Yasin dort pendant le lancement du matin)
- Personne n'est là pour accepter une demande d'autorisation : le lancement ne doit jamais rester bloqué.
- WebFetch : l'appeler UNIQUEMENT sur une adresse renvoyée par WebSearch dans le même lancement. Ne jamais l'appeler sur une adresse construite ou devinée, y compris les pages saykito.github.io/Portfolio/candidature/<slug>/ (c'est ce qui déclenche une demande d'autorisation).
- Vérifier qu'une page est en ligne sans WebFetch : après le push, attendre 2 à 3 minutes puis `gh run list -R saykito/Portfolio --limit 3` (le déploiement « pages build and deployment » du commit doit être « completed / success ») et vérifier que candidature/<slug>/index.html est bien dans origin/main. Si c'est le cas, la page compte comme en ligne.
- Si un outil demande malgré tout une autorisation ou est refusé : ne pas attendre, ne pas réessayer la même chose, passer à l'étape suivante et le signaler en une ligne dans le bilan.

## Situation au 28/11/2026
- Stage BUT2 : une piste retenue (Communauté d'agglomération de Marne et Gondoire). Yasin veut continuer à chercher mieux, surtout en développement. Ne pas recontacter Marne et Gondoire.
- Alternance BUT3 (rentrée 2027) : recherche lancée le 28/11/2026.

## Précisions de Yasin (journal)
- 28/11/2026 : tâche quotidienne, stage BUT2 et alternance BUT3, la qualité avant la quantité, numéros à appeler et lieux où se déplacer, brouillons Gmail uniquement (pas d'envoi automatique).
- 28/11/2026 : pas de mail le samedi ni le dimanche. Le week-end, la tâche cherche et prépare les pages, mais ne crée aucun brouillon de candidature ni de relance ; les pistes par mail trouvées le week-end ont leur brouillon créé le lundi matin. Les appels sont proposés pour le lundi.
- 28/11/2026 : un CV adapté à chaque candidature, selon la catégorie du poste (dev, dev-alternance, data, reseaux, technicien) et l'entreprise, généré par `_outils/cv.py --slug <slug>`. Pour l'alternance BUT3, toujours le CV dev-alternance adapté.
- 10/12/2026 : Yasin a envoyé le guide des stages 2026 - 2027 du département (version du 08/12/2026). Règles mises à jour ci-dessus : tuteur avec 2 ans d'expérience en informatique, convention validée 3 semaines avant le début, gratification 4,50 € net par heure, full télétravail déconseillé, informations de l'annexe 1 à demander à l'entreprise retenue.
- 14/12/2026 : Yasin dort pendant le lancement du matin et ne veut plus de demandes d'autorisation pour les recherches. Voir la section « Fonctionnement sans validation » : WebFetch seulement sur les adresses trouvées par WebSearch, pages vérifiées avec gh run list.
- 16/12/2026 (réponse d'entreprise) : STAGE BUT2 TROUVÉ. Marne et Gondoire (Claire Luce, référente DSI) accueille Yasin en stage du 5 avril au 31 août 2027 (mail du 15/12), Yasin a confirmé les dates le 15/12. La période de stage est entièrement couverte (voir la consigne suivante pour la suite de la recherche de stage). Prochaines étapes côté Yasin : service RH de Marne et Gondoire, convention sur ESUP-Stage avec Thomas Fressin.
- 16/12/2026 : Yasin veut que la tâche CONTINUE à chercher des stages BUT2, mais UNIQUEMENT des offres nettement meilleures que Marne et Gondoire, pour pouvoir changer s'il trouve mieux. Une offre de stage n'est retenue que si elle coche tout : entreprise privée ou grand groupe ; missions réseaux avec une vraie infrastructure (VLAN, routage, supervision, automatisation réseau en Python) OU développement, data ou IA ; niveau BUT2 accepté ; période compatible (début à partir des vacances d'avril 2027, fin au plus tard le 31/08/2027) ; gratifiée ; tuteur informaticien ; pas de full télétravail. Bonus fort : entreprise qui pourrait ensuite le prendre en alternance BUT3 de développement. Après ses études, Yasin veut s'orienter vers les réseaux et l'IA. Zéro offre de stage par jour est la norme : ne jamais proposer une offre moyenne ou équivalente à Marne et Gondoire. Dans le mail et la lettre, ne pas mentionner le stage déjà trouvé. L'alternance BUT3 reste recherchée comme avant.
