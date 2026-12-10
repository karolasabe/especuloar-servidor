# -*- coding: utf-8 -*-
# ============================================================
# DICCIONARIO ALEMÁN DE ESPÉCULO(AR)
# ============================================================
# Borrador del 10 de diciembre de 2026, redactado por Claude a partir de las
# categorías del diccionario en español de servidor.py. Pendiente de revisión
# por una persona hablante nativa de alemán antes de darlo por cerrado.
#
# Para qué se usa:
#   - Clasificar los relatos escritos en alemán sobre su texto original (se
#     suma a la clasificación de su traducción al español, cuando existe).
#   - Sacar del relato original las palabras que aparecen en el fondo de la
#     galaxia, tal como la persona las escribió.
#
# Cómo se escribe cada entrada:
#   - Las mayúsculas, las diéresis y la ß dan lo mismo: "Ärztin", "ärztin" y
#     "Arztin" coinciden; "ß" también reconoce "ss" (Schweiß / Schweiss).
#   - Una palabra suelta de 4 letras o más reconoce también sus terminaciones
#     habituales (-e, -en, -em, -er, -es, -n, -s, -st, -t, -te, -ten, -ern,
#     -este, -esten): "kalt" reconoce kalte, kalten, kälter (sin diéresis:
#     kalter) y kälteste; "scham" reconoce schämt y schämte.
#     En las categorías de profesional solo valen -e, -en, -es, -n, -s, -nen,
#     para que "arzt" no reconozca "ärztin".
#   - "=palabra": solo esa forma exacta, sin terminaciones ("=stille" no debe
#     reconocer "stillen", que es amamantar).
#   - "*palabra": también al final de una palabra compuesta ("*arzt" reconoce
#     Frauenarzt, Hausarzt, Oberarzt).
#   - "palabra*": también al comienzo de una compuesta ("spekulum*" reconoce
#     Spekulumuntersuchung).
#   - Las entradas de varias palabras ("ohne zu fragen") se buscan tal cual.
#   - Dos entradas de una misma categoría no deben reconocer la misma palabra,
#     porque cada coincidencia suma intensidad ("kalt" ya reconoce "Kälte").
#   - Los verbos irregulares y los participios con ge- van escritos aparte
#     ("geschämt", "wehgetan"), porque las terminaciones no los cubren.
# Palabras que se dejaron fuera a propósito, por ambiguas:
#   "sicher" (también "seguramente"), "lieber" (también "más bien"),
#   "Schwester" sola (también "hermana"), "Doktor" solo (Frau Doktor / Herr
#   Doktor van con su género), "laut" (también "según"), "Praxis" sola (también
#   "en la práctica"), "Lust" dentro de compuestas ("Verlust" es pérdida),
#   "Scham" dentro de compuestas ("Schamlippen" son los labios vulvares),
#   "Mann" y "Frau" solos (también "marido" y "mujer", muy frecuentes),
#   "Student" y "Studentin" solos (quien escribe puede serlo), "Liege" sola
#   (también "estoy acostada"), "würde" sola (también "haría").
# ============================================================

PALABRAS_ALEMAN = {
    'dolor_fisico': [
        '*schmerz*', 'weh', 'wehgetan', 'wehtun', 'wehtat',
        'brennen', 'brennt', 'brannte', 'gebrannt', 'brennend',
        'stechen', 'stach', 'gestochen', 'stechend', 'stich',
        'krampf', 'bauchkrampf', 'unterleibskrampf', 'regelkrampf',
        'zwicken', 'zwickte', 'gezwickt', 'kneifen', 'kniff', 'gekniffen',
        'quetschen', 'quetschte', 'gequetscht', 'eingeklemmt',
        'reißen', 'riss', 'gerissen', 'eingerissen', 'aufgerissen', 'dammriss',
        '=wund', 'wunde', 'aufgescheuert', 'entzündet', 'entzündung',
        'bluten', 'blutete', 'geblutet', '*blutung',
        'unerträglich', 'qual', 'quälend', 'gequält', 'höllisch',
        'verletzt', 'verletzung', 'prellung', 'blauer fleck',
        'aua', 'autsch', 'zuckte zusammen', 'zusammengezuckt', 'zusammenzucken',
        'wehen', 'übelkeit', 'schwindel', 'ohnmacht', 'in ohnmacht gefallen',
        'grob', 'grobheit', 'ruppig', 'brutal',
    ],
    'miedo': [
        '*angst', 'ängstlich', 'verängstigt', 'angstvoll', 'beängstigend',
        'furcht', 'fürchtete', 'befürchtete', 'befürchtung',
        'panik', 'panisch', 'panikattacke',
        'schreck', 'erschrocken', 'erschrak', 'erschreckend', 'entsetzt', 'entsetzen',
        'horror', 'grauen', 'grauenhaft', 'gruselig', 'unheimlich', 'albtraum', 'alptraum',
        'nervös', 'nervosität', 'aufgeregt', 'aufregung',
        'anspannung', 'angespannt', 'verkrampft', 'verspannt',
        'unsicher', 'unsicherheit', 'unruhig', 'unruhe',
        'stress', 'gestresst', 'besorgt', 'sorgen gemacht',
        'beklemmend', 'beklemmung', 'mulmig', 'mulmiges gefühl',
        'herzrasen', 'herzklopfen', 'zittern', 'zitterte', 'gezittert',
        'gänsehaut', 'kalter schweiß', 'schweißausbruch',
        'erstarrt', 'gelähmt', 'wie gelähmt', 'starr vor angst',
        'weinen', 'weinte', 'geweint', 'tränen', 'heulen', 'heulte',
        'trauma', 'traumatisch', 'traumatisiert',
        'hilflos', 'hilflosigkeit', 'machtlos', 'ohnmächtig',
        'bedroht', 'bedrohlich', 'wollte weg', 'wollte nur noch weg', 'weglaufen',
        'schlimmste befürchtet', 'erwartete das schlimmste',
    ],
    'verguenza_exposicion': [
        'scham', 'geschämt', 'beschämend', 'beschämt',
        'peinlich', 'peinlichkeit', 'unwohl',
        'nackt', 'nacktheit', 'halbnackt', 'unbekleidet', 'entblößt', 'entblößen',
        'ausziehen', 'auszuziehen', 'ausgezogen',
        'bloßgestellt', 'bloßstellung', 'ausgeliefert', 'zur schau gestellt', 'vorgeführt',
        'begafft', 'angestarrt', 'angeglotzt', 'gemustert', 'beobachtet', 'beobachtung',
        'blicke',
        'intim', 'intimbereich', 'intimsphäre', 'intimität', 'privatsphäre',
        'verletzlich', 'verletzlichkeit', 'verwundbar',
        'erniedrigt', 'erniedrigend', 'erniedrigung',
        'demütigend', 'demütigung', 'gedemütigt', 'entwürdigend', 'würdelos', 'menschenwürde', 'meine würde',
        'wie ein objekt', 'wie ein stück fleisch', 'nur ein körper', 'objektifiziert',
        'rot geworden', 'errötet', 'im boden versinken', 'unsichtbar sein',
        'verurteilt', 'bewertet', 'herablassend', 'herabgesetzt',
    ],
    'sensaciones_frias': [
        'kalt', 'eiskalt', 'eisig', '=eis', 'kühl', 'unterkühlt',
        'gefroren', 'fror', 'frieren', 'gefröstelt', 'frösteln', 'fröstelte',
        'metall', 'metallisch', 'stahl', 'edelstahl', 'eisen', 'blech',
        'chrom', 'verchromt', 'aluminium',
        'steril', 'sterilität', 'klinisch', 'operationssaal', 'op-saal', 'leichenhalle',
        'distanziert', 'distanz', 'unpersönlich', 'mechanisch', 'maschinell', 'roboterhaft',
        'gefühllos', 'emotionslos', 'teilnahmslos', 'routiniert',
        'abgefertigt', 'wie am fließband', 'fließband',
        'hart', 'starr', 'steif', 'glatt', 'rau', 'leblos', '=tot',
    ],
    'sensaciones_calidas': [
        'warm', 'lauwarm', 'angewärmt', 'vorgewärmt', 'gewärmt',
        'kuschelig', 'gemütlich', 'geborgen', 'geborgenheit', 'gut aufgehoben',
        'liebevoll', 'liebe', 'zärtlich', 'zärtlichkeit', 'zuneigung',
        'herzlich', 'herzlichkeit', 'freundlich', 'freundlichkeit', 'nett',
        'sanft', 'sanftheit', 'behutsam', 'vorsichtig', 'achtsam', 'achtsamkeit',
        'einfühlsam', 'einfühlungsvermögen', 'empathisch', 'empathie',
        'verständnisvoll', 'verständnis', 'mitfühlend', 'mitgefühl',
        'respektvoll', 'respekt', 'aufmerksam', 'fürsorglich', 'fürsorge', 'umsorgt',
        'getröstet', 'trost', 'tröstend', 'beruhigend', 'beruhigt', 'ruhig',
        'entspannt', 'entspannung', 'vertrauen', 'vertraut', 'vertrauensvoll',
        'menschlich', 'menschlichkeit', 'verbunden', 'verbundenheit',
        'freude', 'froh', 'glücklich', 'erleichtert', 'erleichterung',
        'dankbar', 'dankbarkeit', 'unterstützt', 'unterstützung',
        'ernst genommen', 'fühlte mich gehört', 'fühlte mich gesehen',
        'hielt meine hand', 'hand gehalten', 'geduldig', 'geduld',
    ],
    'sonido': [
        '*geräusch', 'lärm', 'krach',
        'klick', 'klacken', 'klackte', 'klappern', 'klapperte',
        'scheppern', 'schepperte', 'quietschen', 'quietschte', 'knarren', 'knarzen', 'knarzte',
        'knacken', 'knackte', 'knirschen', 'knirschte', 'klirren', 'klirrte',
        'summen', 'summte', 'surren', 'surrte', 'brummen', 'brummte',
        'piepen', 'piepte', 'piepsen', 'piepste', 'piepton',
        'rascheln', 'raschelte', 'zischen', 'zischte', 'rauschen',
        '=ton', 'töne', 'stimme',
        'flüstern', 'flüsterte', 'geflüstert', 'murmeln', 'murmelte', 'gemurmel', 'getuschel',
        'gelächter', 'lachten',
        'schrie', 'geschrien', 'schrei', 'kreischen',
        'stöhnen', 'stöhnte', 'gestöhnt', 'wimmern', 'wimmerte',
        'schluchzen', 'schluchzte', 'seufzen', 'seufzte', 'keuchen', 'keuchte',
        'atmen', 'atem', 'atmung', 'herzschlag', 'herzton', 'puls', 'pochen', 'pochte',
        '=stille', '=still', 'totenstille', 'schweigen', 'schwieg', 'geschwiegen', 'schweigend',
        'echo', 'hallen', 'hallte', 'widerhall', 'vibration', 'vibrieren', 'vibrierte',
        'musik', 'radio',
    ],
    'aromas': [
        '*geruch', 'riechen', 'riecht', 'roch', 'gerochen',
        'duft', 'duftete', 'gestank', 'stinken', 'stinkt', 'stank', 'gestunken',
        'mief', 'muffig', 'modrig', 'faulig', 'verfault', 'ranzig', 'säuerlich', 'beißend',
        'ekel', 'ekelhaft', 'eklig', 'widerlich',
        'desinfektionsmittel', 'desinfektion', 'desinfiziert', 'sterillium',
        'alkohol', '=jod', 'chlor', 'äther', 'formalin', 'chemisch', 'chemikalien',
        'latex', 'gummi', 'parfüm', 'seife',
        'schweiß', 'blut',
    ],
    'violencia_sexual': [
        'vergewaltigung', 'vergewaltigt', 'vergewaltigen',
        'sexueller übergriff', 'sexuelle übergriffe', 'übergriff', 'übergriffig',
        'sexuelle gewalt', 'gewalt', 'gewaltsam', 'gewalttätig', 'mit gewalt', 'gewalterfahrung',
        'geburtshilfliche gewalt', 'gynäkologische gewalt', 'gewalt unter der geburt',
        'sexueller missbrauch', 'missbrauch', 'machtmissbrauch',
        'belästigung', 'belästigt', 'sexuelle belästigung', 'nötigung', 'genötigt',
        'gegen meinen willen', 'ohne meine zustimmung', 'ohne zustimmung',
        'ohne einwilligung', 'ohne mein einverständnis', 'ohne einverständnis',
        'ohne zu fragen', 'ohne mich zu fragen', 'ohne vorwarnung', 'ohne zu warnen', 'ungefragt',
        'grenzüberschreitung', 'grenzüberschreitend', 'grenzverletzung', 'grenzen überschritten',
        'angefasst', 'begrapscht', 'betatscht', 'befummelt', 'gefummelt',
        'eingedrungen', 'festgehalten', 'hielt mich fest', 'fixiert',
        'ausgenutzt', 'ich sagte nein', 'nein gesagt', 'trotz meines neins', 'stopp gesagt',
    ],
    'placer_deseo': [
        'lust', 'lustvoll', 'genuss', 'genießen', 'genoss', 'vergnügen',
        'orgasmus', 'orgasmen', 'erregung', 'erregt', 'erotisch', 'erotik',
        'sinnlich', 'sinnlichkeit', 'begehren', 'begierde', 'sexuelle lust',
        'angenehm', 'wohlgefühl', 'wohl gefühlt', 'wohltuend', 'gutgetan', 'hat gut getan',
        'fühlte sich gut an', 'gut angefühlt',
        'befreiend', 'befreit', 'selbstbestimmt', 'selbstbestimmung', 'körperliche selbstbestimmung',
        'ermächtigt', 'ermächtigend', 'empowerment', 'gestärkt',
        'zufrieden', 'zufriedenheit', 'erfüllend', 'erfüllt',
        'wunderbar', 'wundervoll', 'großartig', 'toll',
        'mein körper gehört mir', 'körpergefühl', 'neugierig', 'neugier',
    ],
    'profesional_hombre': [
        '*arzt', 'der doktor', 'ein doktor', 'herr doktor',
        'gynäkologe', 'frauenheilkundler', 'urologe', 'radiologe', 'onkologe', 'chirurg',
        'anästhesist', 'pfleger', 'krankenpfleger', 'entbindungspfleger',
        'medizinstudent', 'praktikant', 'assistent',
    ],
    'profesional_mujer': [
        '*ärztin', 'frau doktor', 'doktorin',
        'gynäkologin', 'urologin', 'radiologin', 'onkologin', 'chirurgin',
        'anästhesistin', 'pflegerin', 'krankenpflegerin', 'krankenschwester', 'hebamme',
        'arzthelferin', 'sprechstundenhilfe', 'medizinische fachangestellte', 'doula',
        'medizinstudentin', 'praktikantin', 'assistentin',
    ],
    'artefactos_procedimientos': [
        '*spekulum*', 'spekula', 'entenschnabel',
        '*stuhl',
        'beinhalter', 'beinschalen', 'beinstützen', 'fußstützen', 'steigbügel',
        'untersuchungsliege', 'behandlungsliege', 'pritsche',
        'kolposkop', 'kolposkopie', 'hysteroskop', 'hysteroskopie', 'laparoskopie',
        '*ultraschall*', 'schallkopf', '*sonde', 'transvaginal',
        '*abstrich', 'pap-test', 'bürste', 'bürstchen', 'tupfer', 'wattestäbchen',
        'spatel', 'pinzette', '*zange', 'saugglocke',
        'kürette', 'curette', 'ausschabung', 'abrasio', 'biopsie', 'konisation',
        '*katheter', 'spritze', 'nadel', 'kanüle',
        'betäubung', 'narkose', '=pda', 'periduralanästhesie',
        'skalpell', 'schere', 'dammschnitt', 'episiotomie', 'naht', 'genäht', 'kaiserschnitt',
        '*handschuh', 'gleitgel', 'gleitmittel', '=gel',
        'lampe', 'paravent', 'sichtschutz', 'kittel', 'patientenhemd', 'papierunterlage',
        '*spirale', 'pessar', 'vaginalring', 'pille', 'verhütung', 'kondom',
        'tampon', 'menstruationstasse',
        'mammographie', 'mammografie', 'abtasten', 'abgetastet',
        '*untersuchung', '*vorsorge', 'gynäkologie', '*arztpraxis',
        'klinik', 'krankenhaus', 'kreißsaal', 'entbindung', '=ctg', 'wehenschreiber', 'einlauf',
        'eingriff', 'operation', '=op', 'schwangerschaftsabbruch', 'abtreibung', 'absaugung',
        'einleitung', 'blasensprengung', 'dilatator',
    ],
    'emergentes': [],
}
