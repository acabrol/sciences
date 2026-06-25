#!/usr/bin/env python
"""Insère de courts extraits historiques traduits et leur raisonnement pédagogique."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


@dataclass(frozen=True)
class Voice:
    course: str
    slug: str
    author: str
    work: str
    year: str
    excerpt: str
    translation_note: str
    simple_question: str
    reasoning: tuple[str, ...]
    lesson: str
    source_label: str
    source_url: str


VOICES = (
    Voice(
        "relativite_restreinte/09_referentiels_galileens.md",
        "galilee-navire",
        "Galilée",
        "Dialogue sur les deux grands systèmes du monde, deuxième journée",
        "1632",
        "« Vous ne découvrirez aucun changement dans tous les effets nommés. »",
        "Traduction française condensée du passage du navire.",
        "Enfermé dans la cabine d’un navire avançant uniformément, peut-on savoir s’il bouge sans regarder dehors ?",
        (
            "Les gouttes tombent dans le récipient placé juste dessous.",
            "Les poissons nagent aussi facilement dans toutes les directions.",
            "Les insectes ne s’accumulent pas vers l’arrière du navire.",
            "Le mouvement du navire est commun à la cabine, à l’air et à tous les objets.",
        ),
        "Aucune expérience mécanique interne ne distingue le repos du mouvement rectiligne uniforme. "
        "C’est le principe de relativité galiléenne.",
        "Texte du Dialogue et expérience du navire",
        "https://en.wikisource.org/wiki/Dialogue_Concerning_the_Two_Chief_World_Systems/Second_Day",
    ),
    Voice(
        "relativite_restreinte/17_principe_de_relativite_et_experience_de_michelson_morley.md",
        "einstein-aimant-conducteur",
        "Albert Einstein",
        "Sur l’électrodynamique des corps en mouvement",
        "1905",
        "« L’électrodynamique de Maxwell conduit à des asymétries qui ne paraissent pas inhérentes aux phénomènes. »",
        "Traduction française du début de l’article.",
        "Pourquoi le même courant doit-il recevoir deux explications différentes selon que l’aimant ou le conducteur est déclaré mobile ?",
        (
            "Le phénomène observé dépend seulement du mouvement relatif entre l’aimant et le conducteur.",
            "La théorie ancienne attribue pourtant un champ électrique à un cas et une force magnétique à l’autre.",
            "Einstein prend cette dissymétrie de description comme un signe que les notions de mouvement, d’espace et de temps doivent être révisées.",
        ),
        "Une bonne théorie doit donner des descriptions différentes mais cohérentes d’un même phénomène "
        "dans tous les référentiels inertiels.",
        "Article de 1905, traduction anglaise historique",
        "https://en.wikisource.org/wiki/On_the_Electrodynamics_of_Moving_Bodies",
    ),
    Voice(
        "relativite_restreinte/11_temps_et_relativite_restreinte.md",
        "einstein-simultaneite",
        "Albert Einstein",
        "Sur l’électrodynamique des corps en mouvement, §1",
        "1905",
        "« Toutes nos affirmations où le temps joue un rôle portent sur des événements simultanés. »",
        "Traduction française d’un passage sur la définition du temps.",
        "Que signifie exactement : deux événements éloignés ont lieu au même moment ?",
        (
            "Une seule horloge locale ne suffit pas pour dater deux lieux éloignés.",
            "Il faut placer une horloge en chaque lieu et définir une procédure de synchronisation.",
            "Einstein utilise des signaux lumineux aller-retour et suppose la même vitesse dans les deux sens.",
            "La simultanéité devient ainsi une relation définie par une opération physique.",
        ),
        "Le temps d’un référentiel n’est pas une intuition vague : c’est un réseau d’horloges "
        "synchronisées selon une convention expérimentale précise.",
        "Article de 1905, §1",
        "https://en.wikisource.org/wiki/On_the_Electrodynamics_of_Moving_Bodies",
    ),
    Voice(
        "relativite_restreinte/18_transformations_de_galilee_et_de_lorentz.md",
        "einstein-deux-postulats",
        "Albert Einstein",
        "Sur l’électrodynamique des corps en mouvement",
        "1905",
        "« La lumière se propage toujours dans le vide avec une vitesse déterminée c. »",
        "Traduction française abrégée du second postulat.",
        "Si tous les observateurs inertiels mesurent la même vitesse de la lumière, que faut-il modifier dans les transformations de Galilée ?",
        (
            "Conserver $x'=x-vt$ et $t'=t$ ferait dépendre la vitesse lumineuse de l’observateur.",
            "Il faut donc transformer ensemble la position et le temps.",
            "Les transformations de Lorentz sont construites pour conserver $c$ et l’intervalle d’espace-temps.",
        ),
        "Einstein ne part pas d’une formule compliquée : il impose deux exigences physiques simples, "
        "puis recherche les relations mathématiques compatibles.",
        "Article de 1905",
        "https://en.wikisource.org/wiki/On_the_Electrodynamics_of_Moving_Bodies",
    ),
    Voice(
        "relativite_restreinte/20_diagrammes_despace_temps.md",
        "einstein-eclair-train",
        "Albert Einstein",
        "La Relativité : théorie restreinte et générale",
        "1916",
        "« Des événements simultanés par rapport au quai ne le sont pas par rapport au train. »",
        "Traduction française condensée de l’expérience de pensée du train et des éclairs.",
        "Deux éclairs frappent les extrémités d’un train. Un observateur au milieu du quai et un voyageur au milieu du train sont-ils d’accord sur leur simultanéité ?",
        (
            "L’observateur du quai reçoit les deux signaux lumineux en même temps.",
            "Le voyageur se déplace vers un signal et s’éloigne de l’autre.",
            "Comme il mesure la même vitesse $c$ pour les deux signaux, il ne peut pas conclure qu’ils ont été émis simultanément.",
        ),
        "La simultanéité de deux événements éloignés dépend du référentiel.",
        "Einstein, Relativity, chapitre IX",
        "https://en.wikisource.org/wiki/Relativity:_The_Special_and_General_Theory/Part_I/Chapter_IX",
    ),
    Voice(
        "relativite_generale/08_mecanique_classique.md",
        "newton-loi-inertie",
        "Isaac Newton",
        "Principes mathématiques de la philosophie naturelle, loi I",
        "1687",
        "« Tout corps persévère dans son état de repos ou de mouvement uniforme en ligne droite. »",
        "Traduction française de la première loi.",
        "Que fait un corps lorsqu’aucune force résultante ne le contraint à changer son mouvement ?",
        (
            "Le repos n’est pas un état physiquement privilégié par rapport au mouvement uniforme.",
            "Une force n’est pas nécessaire pour entretenir une vitesse constante.",
            "Une force résultante est nécessaire seulement pour modifier le vecteur vitesse.",
        ),
        "La question correcte n’est plus « qu’est-ce qui maintient le mouvement ? », mais "
        "« qu’est-ce qui produit son changement ? »",
        "Principia, lois du mouvement",
        "https://en.wikisource.org/wiki/The_Mathematical_Principles_of_Natural_Philosophy_(1846)/Axioms,_or_Laws_of_Motion",
    ),
    Voice(
        "relativite_generale/09_gravitation_newtonienne.md",
        "newton-meme-cause",
        "Isaac Newton",
        "Principia, règles du raisonnement en philosophie",
        "1726",
        "« Aux mêmes effets naturels, il faut, autant que possible, assigner les mêmes causes. »",
        "Traduction française de la deuxième règle.",
        "La chute d’une pomme, le mouvement de la Lune et les orbites planétaires peuvent-ils relever d’une seule cause ?",
        (
            "La chute terrestre et l’accélération centripète de la Lune sont comparées.",
            "Une force diminuant comme $1/r^2$ explique les lois orbitales de Kepler.",
            "La même gravitation est appliquée aux objets terrestres et célestes.",
        ),
        "L’unification newtonienne remplace deux mondes séparés — la Terre et le ciel — par une "
        "même loi quantitative.",
        "Principia, Rules of Reasoning",
        "https://en.wikisource.org/wiki/The_Mathematical_Principles_of_Natural_Philosophy_(1846)/BookIII-Rules",
    ),
    Voice(
        "relativite_generale/23_equations_deinstein.md",
        "einstein-chute-libre",
        "Albert Einstein",
        "Idée fondatrice du principe d’équivalence",
        "1907",
        "« Pour l’observateur en chute libre, il n’existe pas de champ gravitationnel. »",
        "Traduction française condensée du raisonnement de 1907.",
        "Pourquoi une personne qui tombe avec son laboratoire ne ressent-elle plus son propre poids ?",
        (
            "Tous les objets du petit laboratoire acquièrent localement la même accélération.",
            "Ils restent donc au repos les uns par rapport aux autres pendant la chute.",
            "L’effet local de la gravitation ressemble à la disparition du champ dans un référentiel accéléré.",
        ),
        "Einstein transforme une observation simple — l’apesanteur en chute libre — en indice que "
        "la gravitation doit être décrite par la géométrie de l’espace-temps.",
        "Einstein Papers Project, principe d’équivalence",
        "https://einsteinpapers.press.princeton.edu/vol2-trans/224",
    ),
    Voice(
        "mecanique_quantique/12_lumiere_et_photons.md",
        "newton-question-lumiere",
        "Isaac Newton",
        "Opticks, Query 29",
        "1704",
        "« Les rayons de lumière ne sont-ils pas de très petits corps émis par les substances brillantes ? »",
        "Traduction française condensée d’une question de l’Opticks.",
        "La lumière doit-elle être pensée comme une onde, comme un flux de corpuscules, ou autrement ?",
        (
            "Newton formule ses interrogations sous forme de « Queries » plutôt que de conclusions définitives.",
            "Les interférences imposeront ensuite une description ondulatoire.",
            "L’effet photoélectrique et les photons réintroduiront une granularité sans revenir simplement aux corpuscules classiques.",
        ),
        "La question de Newton reste féconde parce que la théorie quantique ne choisit pas une image "
        "classique unique : elle associe propagation ondulatoire et détection quantifiée.",
        "Newton, Opticks, Query 29",
        "https://en.wikisource.org/wiki/Opticks_(1704)/Queries",
    ),
    Voice(
        "topos/12_topologie_generale.md",
        "grothendieck-noix",
        "Alexandre Grothendieck",
        "Récoltes et Semailles",
        "1986",
        "« La noix dans un liquide assouplissant. »",
        "Très bref motif original ; le texte étant déjà français, aucune traduction n’est nécessaire.",
        "Face à un problème dur, faut-il frapper plus fort ou transformer lentement le contexte qui le rend difficile ?",
        (
            "La méthode brutale attaque directement la coque avec des outils de plus en plus puissants.",
            "La méthode de Grothendieck laisse les définitions, exemples et analogies pénétrer le problème.",
            "Quand le cadre conceptuel devient suffisamment souple, le problème peut s’ouvrir presque sans force.",
        ),
        "En topologie, on ne calcule pas seulement : on choisit les notions d’ouvert, de voisinage "
        "et de continuité qui rendent visibles les propriétés recherchées.",
        "Présentation de Récoltes et Semailles",
        "https://www.gallimard.fr/catalogue/recoltes-et-semailles/9782072955520",
    ),
    Voice(
        "topos/13_categories_bases.md",
        "grothendieck-enfant-batisseur",
        "Alexandre Grothendieck",
        "Récoltes et Semailles",
        "1986",
        "« L’enfant et le bâtisseur. »",
        "Très bref intitulé caractéristique du texte original.",
        "Peut-on comprendre un domaine en retrouvant la curiosité qui demande d’abord ce que sont les objets et comment ils se relient ?",
        (
            "L’enfant accepte de reprendre les questions élémentaires que les spécialistes jugent déjà réglées.",
            "Le bâtisseur ne résout pas seulement un problème isolé : il crée un langage où de nombreux problèmes trouvent leur place.",
            "Les catégories commencent précisément par les questions les plus simples : quels sont les objets, les flèches et leurs compositions ?",
        ),
        "La simplicité enfantine n’est pas l’absence de rigueur. Elle consiste à ne pas masquer une "
        "incompréhension derrière des mots techniques.",
        "Récoltes et Semailles, présentation éditoriale",
        "https://www.gallimard.fr/catalogue/recoltes-et-semailles/9782072955520",
    ),
    Voice(
        "topos/21_topos_de_grothendieck.md",
        "grothendieck-mer-montante",
        "Alexandre Grothendieck",
        "Métaphore de la « mer montante » dans Récoltes et Semailles",
        "1986",
        "« La mer qui monte. »",
        "Très bref motif original, souvent utilisé pour décrire sa méthode.",
        "Au lieu de franchir séparément chaque récif technique, peut-on élever le niveau général de la théorie jusqu’à les recouvrir ?",
        (
            "On généralise les espaces en sites.",
            "On remplace les fonctions globales par des faisceaux et des règles de recollement.",
            "On cherche un cadre commun où géométrie, algèbre et logique deviennent des aspects d’une même structure.",
        ),
        "Un topos n’est pas seulement une solution à un exercice : c’est une élévation du langage "
        "qui rend comparables de nombreuses situations auparavant séparées.",
        "Grothendieck, Récoltes et Semailles ; présentation de la métaphore",
        "https://www.newyorker.com/magazine/2022/05/16/the-mysterious-disappearance-of-a-revolutionary-mathematician",
    ),
    Voice(
        "topos/01_raisonnement_logique_elementaire.md",
        "aristote-syllogisme",
        "Aristote",
        "Premiers Analytiques",
        "vers 350 av. J.-C.",
        "« Un syllogisme est un discours dans lequel certaines choses étant posées, une autre en résulte nécessairement. »",
        "Traduction française condensée de la définition antique du syllogisme.",
        "Comment être certain qu’une conclusion découle des phrases de départ, indépendamment du sujet dont elles parlent ?",
        (
            "On distingue les prémisses, c’est-à-dire les propositions admises au départ.",
            "On examine uniquement leur forme logique et les termes qu’elles partagent.",
            "Si la forme est valide, la conclusion est nécessaire dès que les prémisses sont vraies.",
        ),
        "La logique étudie la structure du raisonnement. Elle ne garantit pas que les prémisses sont "
        "vraies, mais elle permet de savoir si la conclusion en découle correctement.",
        "Aristote, Prior Analytics, livre I",
        "https://classics.mit.edu/Aristotle/prior.html",
    ),
    Voice(
        "relativite_generale/06_trigonometrie_et_geometrie.md",
        "euclide-pythagore",
        "Euclide",
        "Éléments, livre I, proposition 47",
        "vers 300 av. J.-C.",
        "« Dans les triangles rectangles, le carré du côté opposé à l’angle droit est égal aux carrés des côtés qui le contiennent. »",
        "Traduction française de l’énoncé transmis par Euclide.",
        "Comment calculer une distance oblique à partir de deux déplacements perpendiculaires ?",
        (
            "On construit un carré sur chacun des trois côtés du triangle rectangle.",
            "La démonstration compare les aires par découpages et égalités de triangles.",
            "L’aire du carré de l’hypoténuse est la somme des deux autres, donc $c^2=a^2+b^2$.",
        ),
        "Le théorème est traditionnellement associé à Pythagore, mais des relations numériques "
        "étaient connues plus tôt ; la démonstration classique conservée est celle des Éléments.",
        "Euclide, Elements I.47",
        "https://mathcs.clarku.edu/~djoyce/java/elements/bookI/propI47.html",
    ),
    Voice(
        "mecanique_quantique/08_derivees_et_integrales.md",
        "archimede-cercle",
        "Archimède",
        "De la mesure du cercle, proposition I",
        "IIIe siècle av. J.-C.",
        "« Tout cercle est égal à un triangle rectangle ayant pour côtés le rayon et la circonférence. »",
        "Traduction française condensée de la proposition d’Archimède.",
        "Comment déterminer exactement une aire courbe avec des outils géométriques ?",
        (
            "Archimède encadre le disque par des polygones inscrits et circonscrits.",
            "En augmentant le nombre de côtés, les écarts d’aire deviennent aussi petits qu’on le souhaite.",
            "Le disque a donc l’aire du triangle de base $2\\pi r$ et de hauteur $r$, soit $\\pi r^2$.",
        ),
        "La méthode d’exhaustion préfigure l’idée de limite et d’intégrale : approcher une forme "
        "continue par une suite de formes simples dont on sait calculer l’aire.",
        "Archimède, Measurement of a Circle",
        "https://web.archive.org/web/20210411070836/https://www.math.ubc.ca/~cass/archimedes/circle.html",
    ),
    Voice(
        "mecanique_quantique/19_series_et_transformee_de_fourier.md",
        "fourier-chaleur",
        "Joseph Fourier",
        "Théorie analytique de la chaleur",
        "1822",
        "« Les équations différentielles de la propagation de la chaleur expriment les conditions les plus générales. »",
        "Traduction française modernisée de l’idée d’ouverture de l’ouvrage.",
        "Peut-on décomposer une distribution compliquée de température en oscillations simples que l’on sait faire évoluer ?",
        (
            "On représente la fonction initiale comme une somme de sinus et de cosinus.",
            "Chaque mode évolue indépendamment selon une loi simple.",
            "La somme des modes reconstruits fournit la température ultérieure.",
        ),
        "Une fonction compliquée peut être comprise par son spectre de composantes simples. Cette "
        "idée sera réutilisée pour les ondes, l’imagerie et la relation position–impulsion.",
        "Fourier, Théorie analytique de la chaleur",
        "https://gallica.bnf.fr/ark:/12148/bpt6k1045508v",
    ),
    Voice(
        "mecanique_quantique/13_introduction_aux_idees_quantiques.md",
        "planck-acte-desespoir",
        "Max Planck",
        "Souvenir de la naissance de la loi du rayonnement",
        "1900",
        "« C’était un acte de désespoir. »",
        "Traduction française d’une formule rétrospective de Planck.",
        "Pourquoi les lois classiques prédisent-elles mal le spectre thermique mesuré, surtout aux hautes fréquences ?",
        (
            "Planck cherche d’abord une formule qui reproduit toutes les mesures du corps noir.",
            "Pour compter les états, il suppose que les échanges d’énergie se font par éléments $h\\nu$.",
            "La formule obtenue évite la divergence classique et correspond au spectre observé.",
        ),
        "La quantification n’est pas introduite par goût de l’étrange, mais parce qu’une difficulté "
        "expérimentale résiste aux outils classiques.",
        "APS, histoire de la constante de Planck",
        "https://www.aps.org/archives/publications/apsnews/200010/history.cfm",
    ),
    Voice(
        "mecanique_quantique/36_interpretations_de_la_mecanique_quantique.md",
        "schrodinger-chat",
        "Erwin Schrödinger",
        "La situation présente en mécanique quantique",
        "1935",
        "« On peut même construire des cas tout à fait burlesques. »",
        "Traduction française d’une phrase introduisant le scénario du chat.",
        "Que se passe-t-il si une superposition microscopique commande directement un événement macroscopique ?",
        (
            "Un événement quantique aléatoire déclenche ou non un mécanisme mortel dans une boîte fermée.",
            "La description formelle semble alors associer le chat vivant et le chat mort.",
            "Schrödinger utilise ce paradoxe pour critiquer une application naïve de la superposition au monde macroscopique.",
        ),
        "L’expérience de pensée ne prétend pas que les chats ordinaires sont visiblement dans deux "
        "états ; elle met en évidence le problème de la mesure et de la frontière quantique–classique.",
        "Schrödinger, article de 1935, traduction anglaise",
        "https://www.informationphilosopher.com/solutions/scientists/schrodinger/Schrodingers_Cat.pdf",
    ),
    Voice(
        "mecanique_quantique/09_probabilites.md",
        "pascal-fermat-partis",
        "Blaise Pascal et Pierre de Fermat",
        "Correspondance sur le problème des partis",
        "1654",
        "« Comment partager justement la mise si le jeu est interrompu ? »",
        "Formulation française condensée du problème historique, plutôt qu’une citation littérale d’une lettre.",
        "Deux joueurs ont commencé un jeu équitable, mais doivent s’arrêter avant la victoire : que signifie un partage juste ?",
        (
            "Partager selon les points déjà gagnés ne tient pas compte de la proximité réelle de la victoire.",
            "Pascal et Fermat imaginent les suites possibles du jeu si celui-ci continuait.",
            "La mise est partagée selon la proportion des futurs possibles favorables à chaque joueur.",
        ),
        "La probabilité transforme une question de justice pratique en dénombrement de futurs possibles. "
        "Elle introduit aussi l’idée d’espérance : la valeur actuelle dépend des résultats futurs pondérés.",
        "Histoire du problème des partis",
        "https://www.glennshafer.com/assets/downloads/articles/article50.pdf",
    ),
)


def render(voice: Voice) -> str:
    steps = "\n".join(f"{index}. {step}" for index, step in enumerate(voice.reasoning, start=1))
    return f"""<!-- voix-historique:{voice.slug} -->
## Voix historique — {voice.author}

**Texte :** *{voice.work}* ({voice.year})

> {voice.excerpt}

*{voice.translation_note}*

### La question simple

{voice.simple_question}

### Le raisonnement, étape par étape

{steps}

### Ce qu’il faut retenir

{voice.lesson}

**Source :** [{voice.source_label}]({voice.source_url})
"""


def insert(voice: Voice) -> None:
    path = ROOT / voice.course
    content = path.read_text(encoding="utf-8")
    marker = f"<!-- voix-historique:{voice.slug} -->"
    block = render(voice)
    if marker in content:
        pattern = (
            re.escape(marker)
            + r"\n## Voix historique.*?(?=\n<!-- voix-historique:|\n<!-- experience:|"
            r"\n## Erreurs fréquentes|\n## Exercices|\Z)"
        )
        content, count = re.subn(
            pattern,
            lambda _match: block.rstrip(),
            content,
            count=1,
            flags=re.DOTALL,
        )
        if count != 1:
            raise RuntimeError(f"Bloc historique illisible : {voice.course}")
    else:
        anchor = "\n## Erreurs fréquentes"
        if anchor not in content:
            raise RuntimeError(f"Section Erreurs fréquentes absente : {voice.course}")
        content = content.replace(anchor, "\n" + block + anchor, 1)
    path.write_text(content, encoding="utf-8")


def main() -> None:
    for voice in VOICES:
        insert(voice)
    print(f"{len(VOICES)} encadrés historiques insérés.")


if __name__ == "__main__":
    main()
