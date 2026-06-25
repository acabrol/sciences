#!/usr/bin/env python
"""Ajoute des fiches historiques normalisées sur les expériences clés."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


@dataclass(frozen=True)
class Experiment:
    course: str
    slug: str
    title: str
    people: str
    date_place: str
    question: str
    setup: str
    result: str
    consequences: str
    open_questions: tuple[str, ...]
    sources: tuple[tuple[str, str], ...]


EXPERIMENTS = (
    Experiment(
        "mecanique_quantique/13_introduction_aux_idees_quantiques.md",
        "young-double-fente",
        "Interférences de Young",
        "Thomas Young",
        "1801–1803, Londres, Royal Institution et Royal Society",
        "La lumière est-elle constituée uniquement de corpuscules, ou peut-elle produire des "
        "interférences comme une onde ?",
        "Une lumière cohérente est divisée en deux chemins proches, puis projetée sur un écran. "
        "Les deux contributions peuvent s’ajouter ou s’annuler selon leur différence de trajet.",
        "Une alternance de franges claires et sombres apparaît, incompatible avec une simple "
        "addition de deux faisceaux corpusculaires classiques.",
        "L’expérience établit le caractère ondulatoire de la lumière. Ses versions à photons, "
        "électrons, atomes et molécules soulèvent ensuite la dualité onde-particule.",
        (
            "Comment une figure d’interférence se construit-elle lorsque les particules arrivent une par une ?",
            "Que devient l’interférence lorsqu’une mesure permet de connaître le chemin suivi ?",
        ),
        (("Article historique de Young, Royal Society", "https://doi.org/10.1098/rstl.1804.0001"),),
    ),
    Experiment(
        "relativite_restreinte/17_principe_de_relativite_et_experience_de_michelson_morley.md",
        "michelson-morley",
        "Expérience de Michelson–Morley",
        "Albert A. Michelson et Edward W. Morley",
        "avril–juillet 1887, sous-sol d’Adelbert Dormitory, Cleveland, Ohio, États-Unis",
        "La Terre se déplace-t-elle par rapport à un éther luminifère qui modifierait la vitesse "
        "de la lumière selon l’orientation ?",
        "Un interféromètre sépare la lumière entre deux bras perpendiculaires. L’appareil est "
        "tourné pour rechercher un déplacement des franges dû à un hypothétique « vent d’éther ».",
        "Le déplacement observé est très inférieur à celui attendu et compatible avec un résultat nul.",
        "L’éther mécanique devient inutile. Le résultat prépare l’idée que la vitesse de la "
        "lumière est la même dans tous les référentiels inertiels.",
        (
            "Comment concilier l’invariance de c avec les transformations de Galilée ?",
            "Quelles transformations de l’espace et du temps conservent les lois physiques ?",
        ),
        (("Publication originale", "https://doi.org/10.2475/ajs.s3-34.203.333"),),
    ),
    Experiment(
        "mecanique_quantique/20_physique_atomique_experimentale.md",
        "rutherford-geiger-marsden",
        "Diffusion de Rutherford–Geiger–Marsden",
        "Hans Geiger et Ernest Marsden, sous la direction d’Ernest Rutherford",
        "1909, laboratoire de physique de l’Université de Manchester, Royaume-Uni",
        "La charge positive de l’atome est-elle diffuse, comme dans le modèle de Thomson, ou "
        "concentrée dans une petite région ?",
        "Des particules alpha sont envoyées sur une très mince feuille d’or. Un écran scintillant "
        "compte les particules selon leur angle de déviation.",
        "La majorité traverse presque sans déviation, mais environ une sur plusieurs milliers "
        "est renvoyée à grand angle.",
        "Rutherford propose en 1911 un atome presque vide, contenant un noyau minuscule, massif "
        "et positivement chargé.",
        (
            "Pourquoi les électrons ne s’effondrent-ils pas classiquement sur le noyau ?",
            "Comment les niveaux électroniques et les spectres atomiques doivent-ils être décrits ?",
        ),
        (("Article de Geiger et Marsden", "https://doi.org/10.1098/rspa.1909.0054"),),
    ),
    Experiment(
        "mecanique_quantique/20_physique_atomique_experimentale.md",
        "franck-hertz",
        "Expérience de Franck–Hertz",
        "James Franck et Gustav Hertz",
        "1914, Berlin, Allemagne",
        "Les atomes peuvent-ils absorber n’importe quelle quantité d’énergie, ou seulement des "
        "valeurs déterminées ?",
        "Des électrons accélérés traversent une vapeur de mercure. Le courant collecté est mesuré "
        "en fonction de la tension accélératrice.",
        "Le courant chute périodiquement, avec un espacement d’environ 4,9 V : les électrons "
        "transfèrent exactement 4,9 eV aux atomes de mercure lors d’une collision inélastique.",
        "Le résultat fournit une preuve électrique directe de niveaux d’énergie atomiques discrets.",
        (
            "Comment relier les différences d’énergie aux fréquences lumineuses émises ?",
            "Pourquoi les niveaux autorisés dépendent-ils de la structure de chaque atome ?",
        ),
        (("Prix Nobel de physique 1925", "https://www.nobelprize.org/prizes/physics/1925/summary/"),),
    ),
    Experiment(
        "mecanique_quantique/12_lumiere_et_photons.md",
        "millikan-photoelectrique",
        "Mesure précise de l’effet photoélectrique",
        "Robert A. Millikan",
        "expériences de 1912 à 1915, Ryerson Laboratory, Université de Chicago ; publication en 1916",
        "L’énergie maximale des électrons émis dépend-elle de l’intensité lumineuse ou de la fréquence ?",
        "Une surface métallique propre est éclairée à plusieurs fréquences. Une tension d’arrêt "
        "mesure l’énergie cinétique maximale des électrons émis.",
        "La tension d’arrêt varie linéairement avec la fréquence selon $eV_s=h\\nu-W$. "
        "L’intensité change surtout le nombre d’électrons, pas leur énergie maximale.",
        "L’expérience confirme quantitativement l’équation d’Einstein et mesure la constante de Planck.",
        (
            "Pourquoi l’énergie lumineuse est-elle échangée par quanta ?",
            "Comment la nature ondulatoire de la lumière coexiste-t-elle avec les photons ?",
        ),
        (("Article de Millikan", "https://doi.org/10.1103/PhysRev.7.355"),),
    ),
    Experiment(
        "mecanique_quantique/20_physique_atomique_experimentale.md",
        "davisson-germer",
        "Diffraction de Davisson–Germer",
        "Clinton Davisson et Lester Germer",
        "1927, Bell Telephone Laboratories, New York, États-Unis",
        "Un électron, considéré comme une particule, possède-t-il aussi la longueur d’onde "
        "proposée par Louis de Broglie ?",
        "Un faisceau d’électrons d’énergie contrôlée est envoyé sur un monocristal de nickel. "
        "L’intensité diffusée est mesurée selon l’angle.",
        "Des maxima de diffraction apparaissent. La longueur d’onde déduite coïncide avec $\\lambda=h/p$.",
        "La nature ondulatoire de la matière est confirmée et la mécanique ondulatoire reçoit un "
        "appui expérimental direct.",
        (
            "Que représente physiquement l’onde associée à une particule ?",
            "Comment une mesure localisée émerge-t-elle d’une fonction d’onde étendue ?",
        ),
        (("Article de Davisson et Germer", "https://doi.org/10.1103/PhysRev.30.705"),),
    ),
    Experiment(
        "mecanique_quantique/27_spin.md",
        "stern-gerlach",
        "Expérience de Stern–Gerlach",
        "Otto Stern et Walther Gerlach",
        "nuit du 7 au 8 février 1922, Institut de physique, Francfort-sur-le-Main, Allemagne",
        "L’orientation du moment magnétique atomique est-elle continue ou quantifiée ?",
        "Un faisceau d’atomes d’argent traverse un champ magnétique fortement non uniforme puis "
        "atteint une plaque détectrice.",
        "Le faisceau se sépare en deux traces au lieu de former une bande continue.",
        "L’expérience démontre la quantification spatiale. Elle sera ensuite comprise comme une "
        "manifestation du spin électronique $1/2$.",
        (
            "Pourquoi une mesure selon un axe ne donne-t-elle que deux résultats ?",
            "Que se passe-t-il si plusieurs analyseurs Stern–Gerlach sont placés successivement ?",
        ),
        (("Étude historique détaillée", "https://arxiv.org/abs/1609.09311"),),
    ),
    Experiment(
        "relativite_generale/25_tests_classiques_de_la_relativite_generale.md",
        "eclipse-1919",
        "Expéditions de l’éclipse solaire de 1919",
        "Frank W. Dyson, Arthur Eddington, Edwin Cottingham, Andrew Crommelin et Charles Davidson",
        "29 mai 1919, île de Príncipe et Sobral au Brésil",
        "La gravitation solaire dévie-t-elle la lumière des étoiles selon la prédiction de la "
        "relativité générale, environ 1,75 seconde d’arc au bord du Soleil ?",
        "Pendant l’éclipse totale, des plaques photographiques enregistrent les étoiles proches "
        "du Soleil. Leurs positions sont comparées à des plaques de référence prises sans le Soleil.",
        "Les déplacements retenus sont compatibles avec la prédiction relativiste et supérieurs "
        "à la valeur newtonienne simplifiée.",
        "La relativité générale acquiert une reconnaissance internationale et la lentille "
        "gravitationnelle devient une conséquence observable de la courbure de l’espace-temps.",
        (
            "Quelle précision les plaques de 1919 permettaient-elles réellement ?",
            "Comment tester aujourd’hui la déviation avec des mesures astrométriques plus précises ?",
        ),
        (("Publication des expéditions", "https://doi.org/10.1098/rsta.1920.0009"),),
    ),
    Experiment(
        "relativite_generale/25_tests_classiques_de_la_relativite_generale.md",
        "pound-rebka",
        "Expérience de Pound–Rebka",
        "Robert Pound et Glen A. Rebka Jr.",
        "1959–1960, tour du Jefferson Laboratory, Université Harvard, Cambridge, Massachusetts",
        "La fréquence d’un photon change-t-elle lorsqu’il monte ou descend dans le champ "
        "gravitationnel terrestre ?",
        "Des rayons gamma du fer 57 parcourent environ 22,5 m verticalement. L’effet Mössbauer et "
        "un mouvement Doppler contrôlé permettent de mesurer le minuscule décalage de résonance.",
        "Le décalage fractionnaire mesuré est conforme à $\\Delta\\nu/\\nu=\\Delta\\Phi/c^2$.",
        "Le décalage gravitationnel et la dépendance du rythme des horloges au potentiel "
        "gravitationnel sont confirmés avec une expérience terrestre de précision.",
        (
            "Jusqu’à quelle précision l’invariance de position locale peut-elle être testée ?",
            "Comment ces corrections interviennent-elles dans les horloges atomiques et le GPS ?",
        ),
        (("Article de Pound et Rebka", "https://doi.org/10.1103/PhysRevLett.4.337"),),
    ),
    Experiment(
        "mecanique_quantique/31_intrication_quantique.md",
        "aspect-bell",
        "Test des inégalités de Bell par Alain Aspect",
        "Alain Aspect, Jean Dalibard, Gérard Roger et collaborateurs",
        "1981–1982, Institut d’optique, Orsay, France",
        "Les corrélations quantiques peuvent-elles être reproduites par une théorie locale à "
        "variables cachées ?",
        "Des paires de photons intriqués sont envoyées vers deux analyseurs éloignés. Dans "
        "l’expérience de 1982, les réglages changent pendant le vol des photons.",
        "Les corrélations violent une inégalité de Bell et suivent les prédictions quantiques.",
        "Une large classe de modèles locaux réalistes est exclue. L’intrication devient une "
        "ressource expérimentale pour l’information quantique.",
        (
            "Comment fermer simultanément toutes les failles expérimentales ?",
            "Que signifie la non-localité quantique sans permettre de transmettre un signal plus vite que la lumière ?",
        ),
        (
            ("Article d’Aspect, Dalibard et Roger", "https://doi.org/10.1103/PhysRevLett.49.1804"),
            ("Prix Nobel de physique 2022", "https://www.nobelprize.org/prizes/physics/2022/summary/"),
        ),
    ),
    Experiment(
        "relativite_generale/28_ondes_gravitationnelles.md",
        "ligo-gw150914",
        "Première détection directe d’une onde gravitationnelle",
        "collaborations LIGO Scientific et Virgo",
        "14 septembre 2015, détecteurs de Livingston en Louisiane et Hanford dans l’État de Washington",
        "Les ondulations de l’espace-temps prédites par Einstein peuvent-elles être détectées "
        "directement et utilisées pour observer des objets invisibles ?",
        "Deux interféromètres en L de 4 km mesurent une variation relative de longueur extrêmement "
        "faible et recherchent un même signal avec le décalage temporel attendu.",
        "Le signal GW150914, un « chirp » d’environ 0,2 s, correspond à la fusion de deux trous "
        "noirs d’environ 36 et 29 masses solaires.",
        "La première observation directe confirme les ondes gravitationnelles et ouvre "
        "l’astronomie gravitationnelle.",
        (
            "Quelle population de trous noirs et d’étoiles à neutrons existe dans l’Univers ?",
            "Les signaux observés révèlent-ils des écarts à la relativité générale en champ fort ?",
        ),
        (("Article de découverte GW150914", "https://doi.org/10.1103/PhysRevLett.116.061102"),),
    ),
    Experiment(
        "relativite_generale/06_trigonometrie_et_geometrie.md",
        "eratosthene-terre",
        "Mesure de la circonférence terrestre par Ératosthène",
        "Ératosthène de Cyrène ; méthode conservée dans un récit simplifié de Cléomède",
        "vers 240 av. J.-C., Alexandrie et Syène dans l’Égypte ptolémaïque",
        "Peut-on mesurer la taille de la Terre sans en faire le tour ?",
        "Au solstice d’été, on compare l’ombre d’un gnomon à Alexandrie avec l’absence presque "
        "totale d’ombre à Syène. La distance entre les villes est estimée par les mesures terrestres.",
        "L’angle d’environ 7,2° représente approximativement 1/50 d’un tour. Ératosthène multiplie "
        "donc la distance Alexandrie–Syène par environ 50.",
        "La rotondité de la Terre était déjà admise par des savants grecs ; l’innovation est une "
        "mesure quantitative de sa circonférence à partir de géométrie et d’observations simples.",
        (
            "Quelle longueur exacte représentait le stade utilisé dans le résultat transmis ?",
            "Comment corriger le fait que les villes ne sont pas exactement sur le même méridien ?",
        ),
        (("Méthode transmise par Cléomède", "https://en.wikipedia.org/wiki/Earth%27s_circumference#Eratosthenes"),),
    ),
    Experiment(
        "relativite_generale/09_gravitation_newtonienne.md",
        "cavendish-densite-terre",
        "Expérience de Michell–Cavendish",
        "appareil conçu par John Michell ; expérience réalisée par Henry Cavendish",
        "1797–1798, maison-laboratoire de Cavendish à Clapham Common, Londres",
        "La faible attraction gravitationnelle entre des masses de laboratoire est-elle mesurable, "
        "et permet-elle de déterminer la densité moyenne de la Terre ?",
        "Deux petites masses sont fixées à une barre suspendue par un fil de torsion. Deux grandes "
        "masses de plomb les attirent et font tourner très légèrement la barre.",
        "Cavendish obtient une densité moyenne terrestre proche de la valeur moderne. En notation "
        "actuelle, ses données permettent aussi de déduire une valeur de la constante $G$.",
        "La gravitation devient mesurable entre objets ordinaires. Il faut toutefois éviter "
        "l’anachronisme : Cavendish présente son but comme « déterminer la densité de la Terre ».",
        (
            "Pourquoi $G$ reste-t-elle aujourd’hui l’une des constantes fondamentales les moins précisément connues ?",
            "Comment isoler une force gravitationnelle minuscule des vibrations, courants d’air et effets électriques ?",
        ),
        (("Cavendish, article original de 1798", "https://doi.org/10.1098/rstl.1798.0022"),),
    ),
    Experiment(
        "relativite_restreinte/19_dilatation_du_temps_et_contraction_des_longueurs.md",
        "hafele-keating",
        "Horloges atomiques de Hafele–Keating",
        "Joseph C. Hafele et Richard E. Keating",
        "octobre 1971, vols commerciaux autour du monde vers l’est puis vers l’ouest",
        "Des horloges transportées à vitesse aérienne accumulent-elles réellement un temps "
        "différent d’horloges restées au sol ?",
        "Quatre horloges atomiques au césium voyagent autour du monde. Elles sont comparées avant "
        "et après les vols à des horloges de l’Observatoire naval des États-Unis.",
        "Les horloges du vol vers l’est perdent du temps et celles du vol vers l’ouest en gagnent, "
        "dans les incertitudes prévues par la combinaison des effets cinématique et gravitationnel.",
        "La dilatation du temps n’est pas seulement un effet de particules rapides : elle est "
        "mesurable avec des horloges macroscopiques et doit être corrigée dans les systèmes de navigation.",
        (
            "Pourquoi l’altitude accélère-t-elle l’horloge tandis que la vitesse la ralentit ?",
            "Comment séparer expérimentalement les contributions de la relativité restreinte et générale ?",
        ),
        (
            ("Résultats observés, Science 1972", "https://doi.org/10.1126/science.177.4044.168"),
            ("Prédictions, Science 1972", "https://doi.org/10.1126/science.177.4044.166"),
        ),
    ),
)

IMAGE_BY_SLUG = {
    "young-double-fente": "experiences/double_fente.png",
    "michelson-morley": "physique/interferometre_michelson.png",
    "rutherford-geiger-marsden": "experiences/rutherford.png",
    "franck-hertz": "experiences/franck_hertz.png",
    "millikan-photoelectrique": "physique/effet_photoelectrique.png",
    "davisson-germer": "experiences/davisson_germer.png",
    "stern-gerlach": "physique/stern_gerlach.png",
    "eclipse-1919": "experiences/eclipse_1919.png",
    "pound-rebka": "experiences/pound_rebka.png",
    "aspect-bell": "experiences/test_bell.png",
    "ligo-gw150914": "experiences/ligo.png",
    "eratosthene-terre": "experiences/eratosthene.png",
    "cavendish-densite-terre": "experiences/cavendish.png",
    "hafele-keating": "experiences/hafele_keating.png",
}


def render(experiment: Experiment) -> str:
    questions = "\n".join(f"- {question}" for question in experiment.open_questions)
    sources = " · ".join(f"[{label}]({url})" for label, url in experiment.sources)
    image = IMAGE_BY_SLUG[experiment.slug]
    return f"""<!-- experience:{experiment.slug} -->
## Expérience clé — {experiment.title}

![Schéma — {experiment.title}](../assets/schemas/{image})

| Élément | Description |
|---|---|
| **Expérimentateurs** | {experiment.people} |
| **Date et lieu** | {experiment.date_place} |
| **Question testée** | {experiment.question} |
| **Dispositif** | {experiment.setup} |
| **Résultat obtenu** | {experiment.result} |
| **Portée scientifique** | {experiment.consequences} |

### Questions et problèmes soulevés

{questions}

**Sources :** {sources}
"""


def insert(experiment: Experiment) -> None:
    path = ROOT / experiment.course
    content = path.read_text(encoding="utf-8")
    marker = f"<!-- experience:{experiment.slug} -->"
    block = render(experiment)
    if marker in content:
        pattern = (
            re.escape(marker)
            + r"\n## Expérience clé.*?(?=\n<!-- experience:|\n<!-- voix-historique:|"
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
            raise RuntimeError(f"Bloc d’expérience illisible : {experiment.course}")
    else:
        heading = "\n## Erreurs fréquentes"
        if heading not in content:
            raise RuntimeError(f"Section Erreurs fréquentes absente : {experiment.course}")
        content = content.replace(heading, "\n" + block + heading, 1)
    path.write_text(content, encoding="utf-8")


def main() -> None:
    for experiment in EXPERIMENTS:
        insert(experiment)
    print(f"{len(EXPERIMENTS)} fiches d’expériences insérées.")


if __name__ == "__main__":
    main()
