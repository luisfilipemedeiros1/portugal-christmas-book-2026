# Christmas in Portugal: the words of the book (second pass, 6 Dec 2026).
# Each chapter is one stop on the trip, told as a run of pages: a double-page photograph,
# story pages with an inset picture, big photographs with small framed insets, and a
# timeline. Pictures are keys into img/ (see credits.json).
# Rules: US English, no em dashes, facts checked against the sources listed per chapter.
# Keep out: anything private about plans or people, booking or phone numbers, street addresses.

TITLE = "Christmas in Portugal"
DATES = "14 to 22 December 2026"
FOR = "For Liana and Shelly"
FROM = "With love from Stephen and Luís"
COVER_IMG = "cover_chiado"
COVER_SUB = "Old streets and river light at Christmastime, written for the two of you."
BACK_IMG = "ribeira"

DEDICATION = [
    "Dear Liana and Shelly,",
    "Every place you will walk through this week has been lived in for a very long time. Kings and fishermen, monks and poets, merchants who got rich on pepper and wine, all left something behind in the stone. We wanted you to arrive knowing a little of who they were.",
    "So this is your own book of Portugal. Read a chapter the night before, or in the car, or just turn the pages for the pictures. When the trip is over we will fill the last part with your own photographs and print the whole thing for you to keep.",
    "Welcome to our country. Feliz Natal.",
]

INTRO_PAGES = [
    ("hero", dict(
        img="presepio", label="Before we start", title="A Portuguese Christmas",
        text="Here Christmas is a family dinner before it is anything else. On the night of the 24th, the <i>consoada</i>, the table fills with salt cod and boiled greens, all drowned in olive oil, and many families walk out afterwards to the midnight Missa do Galo, the Mass of the Rooster. The season runs on to the 6th of January, the Dia de Reis.",
        insets=[("xmas_tram", "A Lisbon tram dressed for the holidays.")],
    )),
    ("story", dict(
        img="bolo_rei", cap="Bolo-rei, the crown cake, glittering with candied fruit.", label="At the table", title="The sweets of December",
        paras=[
            "Portuguese Christmas sweets have a lot of eggs and sugar in them, a habit inherited from the convents. You will meet <b>rabanadas</b>, slices of bread soaked in milk or wine, fried and rolled in cinnamon sugar, and <b>filhoses</b>, little clouds of fried dough.",
            "The queen of the table is the <b>bolo-rei</b>, a ring of soft bread crowned with candied fruit. Lisbon's Confeitaria Nacional is credited with bringing the recipe from France in the 1870s. It used to hide a dried fava bean and a tiny charm inside. Whoever found the bean bought next year's cake.",
        ],
    )),
]

TIMELINE_900 = [
    ("1128", "Afonso Henriques wins the Battle of São Mamede and takes control of the County of Portugal."),
    ("1143", "Treaty of Zamora: León recognizes Portugal as a kingdom. Afonso Henriques is its first king."),
    ("1147", "Lisbon is taken from the Moors after a siege, with the help of crusaders on their way to the Holy Land."),
    ("1255", "Lisbon becomes the seat of the royal court under Afonso III."),
    ("1386", "Treaty of Windsor with England, the oldest alliance in the world still in force."),
    ("1415", "Ceuta, in North Africa, is captured. The Age of Discovery begins."),
    ("1498", "Vasco da Gama reaches India by sea."),
    ("1500", "Pedro Álvares Cabral lands in Brazil."),
    ("1580", "Philip II of Spain takes the Portuguese crown. Independence returns on 1 December 1640."),
    ("1755", "The Great Lisbon Earthquake destroys much of the capital on 1 November."),
    ("1807", "Napoleon invades. The royal court sails to Brazil and rules from Rio de Janeiro."),
    ("1910", "The monarchy falls. Portugal becomes a republic on 5 October."),
    ("1974", "The Carnation Revolution of 25 April ends almost fifty years of dictatorship."),
    ("1986", "Portugal joins the European Economic Community, today's European Union."),
]

# The route map: (label, lat, lon, label side, day)
STOPS = [
    ("Lisbon", 38.722, -9.139, "r", "14, 15, 21, 22 Dec"),
    ("Sintra", 38.800, -9.388, "l", "16 Dec"),
    ("Óbidos", 39.360, -9.157, "l", "17 Dec"),
    ("Porto and Gaia", 41.150, -8.611, "l", "17 to 19 Dec"),
    ("Buçaco", 40.376, -8.364, "r", "19 Dec"),
    ("Avelar", 39.926, -8.360, "r", "19 to 21 Dec"),
]
ROUTE = ["Lisbon", "Sintra", "Lisbon", "Óbidos", "Porto and Gaia", "Buçaco", "Avelar", "Lisbon"]

CHAPTERS = [
# ------------------------------------------------------------------ 1
dict(
    id="01-lisbon-lights", n="1", day="Monday 14 December", title="Lisbon by Christmas light",
    places="Anjos · Intendente · Rossio · Rua Augusta · Praça do Comércio",
    intro="You land in the morning and sleep off the flight, then wake to a city that has already lit up for Christmas. The Baixa, Lisbon's downtown, lies in the valley between two hills, and in December it is strung with light from the Rossio all the way down to the river.",
    tl_title="Downtown Lisbon",
    pages=[
        ("spread", ("lights", "Rua Augusta in December, lit from balcony to balcony.")),
        ("story", dict(
            img="rossio", cap="The Rossio and its pavement of black and white waves.", title="Lisbon's living room",
            inset=("calcada", "Calçada portuguesa: limestone and basalt, set by hand."),
            paras=[
                "Your first walk starts in Anjos, an old working neighborhood where the trams squeal round the corners, and drops downhill past the Largo do Intendente, where one house wears a coat of painted tiles. Ten minutes later the street opens and you are standing in the Rossio.",
                "For eight hundred years this has been the square where Lisbon comes to be seen. It has held markets and bullfights and, in darker centuries, the bonfires of the Inquisition, whose palace stood where the National Theater now glows at the north end. Look down as you cross. The stones under your feet were laid by hand in a pattern of waves that Lisboetas call the wide sea.",
            ],
        )),
        ("hero", dict(
            img="rossio_lights", label="The first evening", title="A square dressed for December",
            text="At Christmas the Rossio's fountains are ringed with light, and somewhere nearby the city usually plants a giant bauble you can walk right into. Behind the square, Rossio station hides its platforms behind two carved horseshoe doors. On Wednesday morning one of its trains will carry you up to Sintra.",
            insets=[("bauble", "A bauble big enough to walk through."), ("rossio_station", "Rossio station, all carved stone and horseshoe arches."), ("ginja_bar", "A Ginjinha, the tiny cherry-liqueur bar just off the Rossio.")],
        )),
        ("hero", dict(
            img="xmas_rossio_tree", label="Natal em Lisboa", title="A tree made of light",
            text="Lisbon does Christmas in the open air. The tree in the Rossio is a tall cone of white bulbs wound around a frame, set right beside the column of King Pedro IV, and children run circles around it while their parents stand with roasted chestnuts in paper cones. All down the Baixa the shopfronts compete, and some whole buildings are wrapped in light from the pavement to the roof.",
            insets=[("xmas_bauble_red", "The red bauble, with the crowd walking through it."), ("xmas_blue_building", "A corner of the Baixa dressed in blue and white."), ("xmas_lisboa_letters", "Lisboa, spelled out in lights.")],
        )),
        ("mosaic", dict(
            label="Boas Festas", title="Lisbon in December",
            intro="Look up as you walk. Garlands, stars and ribbons of light hang over almost every street between the Rossio and the river.",
            items=[("xmas_rossio_theatre", "The Rossio tree, with the National Theater lit red behind it."), ("xmas_star_garland", "A ribbon of stars over a Baixa street."), ("xmas_comercio_arch", "The arch and the great tree on a bright winter afternoon."), ("xmas_boas_festas", "Boas Festas at the Marquês de Pombal roundabout.")],
        )),
        ("story", dict(
            img="arch", cap="The triumphal arch at the foot of Rua Augusta.", title="Through the arch to the river",
            inset=("xmas_comercio_day", "The Christmas tree in the palace yard, on a blue December day."),
            paras=[
                "From the Rossio, Rua Augusta runs dead straight to the water, a street so orderly it feels almost un-Portuguese. There is a reason for that, and you will hear it on your last day: after the earthquake of 1755 this whole district was redrawn with a ruler.",
                "At the bottom stands the arch, planned during the rebuilding and only finished in 1875. Glory sits on top, crowning Valor and Genius. Walk under it and the city falls away into the Praça do Comércio, a great yellow square with one side open to the Tagus. Lisboetas still call it the Terreiro do Paço, the palace yard, after the royal palace the earthquake took.",
            ],
        )),
        ("hero", dict(
            img="tree_night", label="Christmas on the river", title="The tree in the palace yard",
            text="Each December the city raises a tall Christmas tree in the square, and on a damp night its lights double in the wet stones. In the middle, King José I sits on his bronze horse looking out to sea, as he has since 1775.",
            insets=[("comercio", "Praça do Comércio from the river."), ("comercio_air", "The square from above, with the Tagus at its feet.")],
        )),
        ("timeline", None),
        ("qimg", dict(img="santaluzia", text="Quem não viu Lisboa, não viu coisa boa. Whoever has not seen Lisbon has never seen anything good.", who="A Lisbon saying")),
    ],
    timeline=[
        ("1147", "Lisbon is taken by Afonso Henriques. The Rossio grows up outside the old walls."),
        ("1755", "The earthquake flattens the Baixa and the royal palace on the river."),
        ("1775", "The bronze statue of King José I is unveiled in Praça do Comércio."),
        ("1875", "The Rua Augusta Arch is finally finished, more than a century after it was planned."),
        ("1890", "Rossio station opens behind its neo-Manueline horseshoe doors."),
        ("1908", "King Carlos and his heir are assassinated in Praça do Comércio on 1 February."),
    ],
    sources=[
        ("Rossio (Wikipedia)", "https://en.wikipedia.org/wiki/Rossio"),
        ("Rua Augusta Arch (Wikipedia)", "https://en.wikipedia.org/wiki/Rua_Augusta_Arch"),
        ("Praça do Comércio (Wikipedia)", "https://en.wikipedia.org/wiki/Pra%C3%A7a_do_Com%C3%A9rcio"),
        ("Rossio railway station (Wikipedia)", "https://en.wikipedia.org/wiki/Rossio_railway_station"),
        ("Portuguese pavement (Wikipedia)", "https://en.wikipedia.org/wiki/Portuguese_pavement"),
        ("Lisbon Regicide (Wikipedia)", "https://en.wikipedia.org/wiki/Lisbon_Regicide"),
    ],
),
# ------------------------------------------------------------------ 2
dict(
    id="02-old-lisbon", n="2", day="Tuesday 15 December, morning", title="The old hills by tuk-tuk",
    places="Alfama · Sé · Santa Luzia · Portas do Sol · Castelo de São Jorge · Graça · Mouraria",
    intro="The tuk-tuk climbs where cars give up. This morning belongs to the oldest Lisbon, a knot of lanes the earthquake mostly spared, still following the paths of the Moorish town that stood here a thousand years ago.",
    tl_title="The old hills",
    pages=[
        ("spread", ("alfama_roofs", "Alfama's roofs tumbling toward the Tagus, seen from the Portas do Sol.")),
        ("story", dict(
            img="castle_hill", cap="The Castelo de São Jorge on its hill above the Baixa.", title="A Moorish city",
            inset=("battlements", "The castle walls, restored in the 1940s."),
            paras=[
                "For more than four hundred years Lisbon was al-Ushbuna, a Moorish city of traders and gardens. Alfama takes its name from the Arabic al-hamma, usually read as baths or springs, and its lanes still twist downhill the way they did then.",
                "In 1147 Afonso Henriques, the first king of Portugal, laid siege to the city with the help of crusaders from northern Europe, many of them English, who had stopped on their way to the Holy Land. The siege lasted about four months. When the city surrendered, the hilltop citadel became the Castelo de São Jorge, and kings lived up there until a new palace went up by the river.",
            ],
        )),
        ("hero", dict(
            img="portas_sol", label="The viewpoints", title="Santa Luzia and the Portas do Sol",
            text="Two terraces hang over Alfama, a few steps apart. Santa Luzia is a little garden with walls of blue tiles. One panel shows the crusaders storming the castle, another shows the riverside palace square as it looked before 1755. Next door, the Portas do Sol looks straight down on the roofs, with the white dome of Santa Engrácia floating above them.",
            insets=[("siege_tiles", "Tiles at Santa Luzia: the Christian army at the castle walls."), ("praca_tiles", "The waterfront before the earthquake, in blue and white."), ("peacock", "Peacocks still wander the castle gardens.")],
        )),
        ("story", dict(
            img="se_lisboa", cap="Tram 28 rattling past the Sé.", title="The cathedral and the little yellow tram",
            inset=("tram28", "Tram 28, the old route through the hills."),
            paras=[
                "The king began the <b>Sé</b>, Lisbon's cathedral, in the same year he took the city, on the site of the main mosque. It still looks like what it was meant to be, a fortress for God, with two square towers and walls thick enough to hold off a siege.",
                "Just below it, in the 1190s, a boy named Fernando was born. The world knows him as Saint Anthony of Padua, but Lisbon has never let him go, and his feast on 13 June turns the whole of Alfama into a street party. Outside, the yellow trams of line 28 squeeze past the cathedral with an inch to spare. Electric trams have climbed these hills since 1901.",
            ],
        )),
        ("mosaic", dict(
            label="From the tuk-tuk", title="Up the hill to Graça",
            intro="Above Alfama the tuk-tuk keeps climbing, through stairways and squares too small for anything wider, toward the city's highest viewpoints.",
            items=[("alfama_steps", "An Alfama stairway as the lamps come on."), ("alfama", "A tuk-tuk squeezing through Alfama."), ("saovicente", "São Vicente de Fora, founded after the siege of 1147."), ("mouraria", "Rua da Mouraria, the old Moorish quarter.")],
        )),
        ("hero", dict(
            img="alfama_lane", label="Mouraria", title="Where fado was born",
            text="After the conquest, the Moors who stayed were moved outside the walls, onto the slope that became the Mouraria. Two centuries ago it was a rough, musical place of taverns and sailors, and fado grew up in its rooms. You will come back for the music on your last night in Lisbon.",
            insets=[("fado_mural", "A street mural of fado singers and guitarists."), ("lisbon", "Sunset from Graça, looking across at the castle.")],
        )),
        ("timeline", None),
        ("qimg", dict(img="lisbon_night", text="Over seven hills, which are as many points of observation, Lisbon is scattered.", who="Fernando Pessoa, 1925")),
    ],
    timeline=[
        ("711", "Moorish armies cross into Iberia. Lisbon becomes al-Ushbuna."),
        ("1147", "Siege and conquest of Lisbon. Work starts on the Sé."),
        ("1195", "Fernando, later Saint Anthony, is born near the cathedral, by the usual date."),
        ("1255", "The court settles in Lisbon. The castle becomes a royal palace."),
        ("1755", "The earthquake hits. Alfama, on rock, comes through better than the Baixa."),
        ("1901", "Electric trams start running in Lisbon."),
        ("1938", "A major restoration begins and gives the castle the battlements you see now."),
    ],
    sources=[
        ("Alfama (Wikipedia)", "https://en.wikipedia.org/wiki/Alfama"),
        ("Siege of Lisbon (Wikipedia)", "https://en.wikipedia.org/wiki/Siege_of_Lisbon"),
        ("Lisbon Cathedral (Wikipedia)", "https://en.wikipedia.org/wiki/Lisbon_Cathedral"),
        ("São Jorge Castle (Wikipedia)", "https://en.wikipedia.org/wiki/S%C3%A3o_Jorge_Castle"),
        ("Miradouro de Santa Luzia (Wikipedia)", "https://en.wikipedia.org/wiki/Miradouro_de_Santa_Luzia"),
        ("Monastery of São Vicente de Fora (Wikipedia)", "https://en.wikipedia.org/wiki/Monastery_of_S%C3%A3o_Vicente_de_Fora"),
        ("Anthony of Padua (Wikipedia)", "https://en.wikipedia.org/wiki/Anthony_of_Padua"),
        ("Mouraria (Wikipedia)", "https://en.wikipedia.org/wiki/Mouraria"),
        ("Fernando Pessoa, Lisbon: What the Tourist Should See (1925)", "https://en.wikipedia.org/wiki/Lisbon:_What_the_Tourist_Should_See"),
    ],
),
# ------------------------------------------------------------------ 3
dict(
    id="03-chiado", n="3", day="Tuesday 15 December, afternoon", title="Chiado, the park and Bairro Alto",
    places="Chiado · Largo de São Carlos · Parque Eduardo VII · Bairro Alto",
    intro="The afternoon belongs to the elegant side of Lisbon, the old quarter of poets and booksellers. Later, up on the hill, a park turns into a Christmas fair.",
    tl_title="Chiado and the upper town",
    pages=[
        ("spread", ("chiado", "The Chiado at dusk, dressed for Christmas.")),
        ("story", dict(
            img="chiado_terrace", cap="Café tables spill across the Chiado pavement.", title="Where the poets sat",
            inset=("pessoa", "Pessoa in bronze, at his table outside A Brasileira."),
            paras=[
                "For two hundred years the Chiado has been where Lisbon dresses up. Writers argued in its cafés, and the city came here to buy its gloves and its books. <b>A Brasileira</b> opened in 1905 to sell Brazilian coffee, and it is said to have taught Lisbon to order a <b>bica</b>, the small strong coffee you will soon be drinking twice a day.",
                "Fernando Pessoa was a regular. He was a shy office clerk by day and, by night, the greatest Portuguese poet of the last century, writing under more than seventy invented names. Today he sits outside the café in bronze, and strangers pull up a chair beside him for a photograph.",
            ],
        )),
        ("hero", dict(
            img="bertrand_night", label="Books and fire", title="The oldest bookshop in the world",
            text="A few doors along, Livraria Bertrand has sold books since 1732, and the Guinness book calls it the oldest bookshop still trading. In August 1988 a fire tore through the Chiado and destroyed eighteen buildings. The architect Álvaro Siza rebuilt them behind their old facades so carefully that most people never guess.",
            insets=[("bertrand", "Inside Bertrand, a run of vaulted rooms lined with books."), ("armazens", "The Armazéns do Chiado, rebuilt after the fire, in its Christmas lights."), ("chiado_lit", "Christmas lights in the Largo do Chiado.")],
        )),
        ("story", dict(
            img="saocarlos", cap="The Teatro Nacional de São Carlos.", title="An opera house and a poet's window",
            inset=("santajusta", "The Santa Justa lift, linking the Baixa to the Carmo."),
            paras=[
                "Around the corner, in a quiet square, is the <b>São Carlos</b> opera house. After the earthquake, Lisbon's merchants wanted their opera back quickly, and the theater was built in about six months and opened in 1793. It was modeled on the San Carlo in Naples.",
                "Across the little square is the building where Pessoa was born in 1888. Below the Chiado, the iron tower of the <b>Santa Justa</b> lift has carried people up from the Baixa since 1902. Its designer, Raoul Mesnier du Ponsard, was born in Porto, and he spent years hearing people credit the work to Gustave Eiffel.",
            ],
        )),
        ("hero", dict(
            img="wonder", label="Up the hill", title="Wonderland in the park",
            text="At the top of the Avenida da Liberdade, the Parque Eduardo VII takes its name from the British king who visited in 1903 to renew the old alliance. Each December it becomes Wonderland Lisboa, with a skating rink and a big wheel, and the smell of roasting chestnuts. As night falls the Bairro Alto, laid out on a grid in the 1500s, fills with music.",
            insets=[("saopedro", "From São Pedro de Alcântara, the castle across the valley."), ("bica", "The Bica funicular, climbing since 1892."), ("bairroalto", "An evening street in the Bairro Alto.")],
        )),
        ("timeline", None),
        ("quote", ("My homeland is the Portuguese language.", "Fernando Pessoa, as Bernardo Soares, The Book of Disquiet")),
    ],
    timeline=[
        ("1513", "Building begins on the Bairro Alto, one of Lisbon's first planned neighborhoods."),
        ("1732", "Livraria Bertrand opens its doors."),
        ("1793", "The São Carlos opera house opens, modeled on the San Carlo in Naples."),
        ("1888", "Fernando Pessoa is born on the Largo de São Carlos."),
        ("1902", "The Santa Justa lift opens."),
        ("1905", "Café A Brasileira opens in the Chiado."),
        ("1988", "The Chiado fire. Álvaro Siza leads the rebuilding."),
    ],
    sources=[
        ("Chiado (Wikipedia)", "https://en.wikipedia.org/wiki/Chiado"),
        ("Livraria Bertrand (Wikipedia)", "https://en.wikipedia.org/wiki/Livraria_Bertrand"),
        ("Teatro Nacional de São Carlos (Wikipedia)", "https://en.wikipedia.org/wiki/Teatro_Nacional_de_S%C3%A3o_Carlos"),
        ("Fernando Pessoa (Wikipedia)", "https://en.wikipedia.org/wiki/Fernando_Pessoa"),
        ("Santa Justa Lift (Wikipedia)", "https://en.wikipedia.org/wiki/Santa_Justa_Lift"),
        ("Edward VII Park (Wikipedia)", "https://en.wikipedia.org/wiki/Edward_VII_Park"),
        ("Bairro Alto (Wikipedia)", "https://en.wikipedia.org/wiki/Bairro_Alto"),
        ("Elevador da Bica (Wikipedia)", "https://en.wikipedia.org/wiki/Elevador_da_Bica"),
    ],
),
# ------------------------------------------------------------------ 4
dict(
    id="04-sintra", n="4", day="Wednesday 16 December", title="Sintra, the romantic mountain",
    places="Rossio station · Quinta da Regaleira · National Palace · Monserrate · Sintra Mágica",
    intro="Forty minutes by train from the Rossio, the hills turn green and misty and the palaces begin. Kings came here for the cool air for six hundred years, and after them came the poets.",
    tl_title="Sintra",
    pages=[
        ("spread", ("mouros_view", "Sintra from the walls of the Moorish castle, the palace chimneys white in the town below.")),
        ("story", dict(
            img="sintrapalace", cap="The National Palace and its two great chimneys.", title="A palace with a famous kitchen",
            inset=("swans", "The Swan Room ceiling, each swan in its own pose."),
            paras=[
                "In the middle of the town stands the <b>National Palace</b>, the best preserved royal palace of medieval Portugal, lived in from the early 1400s until the end of the monarchy. You will know it at once by its two white cones. They are kitchen chimneys, about 33 meters tall by the usual figure, built to draw the smoke from roasting fires big enough for a royal household.",
                "Inside, almost every room is named for what is painted on its ceiling. There are swans and coats of arms. There are also magpies, and they come with the best story in the building.",
            ],
        )),
        ("hero", dict(
            img="palace_tiles", label="Inside the palace", title="The room of the magpies",
            text="King João I, the story goes, was caught kissing one of the queen's ladies. The court gossiped, and the king answered by having the ceiling painted with magpies, a hundred and thirty-six of them by the usual count, one for each chattering lady. Each bird holds a ribbon with the words <i>por bem</i>, for good.",
            insets=[("magpies", "The magpie ceiling."), ("pena", "Pena Palace, high on the ridge above the town.")],
        )),
        ("story", dict(
            img="reg_palace", cap="The palace of the Quinta da Regaleira.", title="Monteiro of the Millions",
            inset=("reg_knocker", "A lion guards one of the Regaleira's carved doors."),
            paras=[
                "The <b>Quinta da Regaleira</b> is the last and strangest of Sintra's dreams. António Augusto Carvalho Monteiro was born in Rio de Janeiro and made a fortune in Brazilian coffee and gems. Lisbon called him Monteiro of the Millions. He bought the estate in the 1890s.",
                "He hired Luigi Manini, an Italian who had painted stage sets for the opera, and together they filled the hillside with a palace, a chapel and a garden full of riddles. Little of it is what it seems. Paths end at grottoes, grottoes open into tunnels, and the tunnels lead you down into the earth.",
            ],
        )),
        ("hero", dict(
            img="regaleira", label="Down the well", title="The Initiation Well",
            text="Its spiral stair winds 27 meters down into the rock, nine landings deep, like a tower built upside down. It was never meant to hold water. Visitors climb down into the half dark and leave through a tunnel that comes out by a lake and a little waterfall. Look up from the bottom and you will see a coin of sky ringed with ferns.",
            insets=[("well_up", "Looking up from the bottom of the well."), ("reg_chapel", "The chapel of the Holy Trinity."), ("reg_garden", "Towers and turrets in the gardens.")],
        )),
        ("diagram", None),
        ("story", dict(
            img="monserrate", cap="Monserrate, a palace from a fairy tale.", title="Byron's glorious Eden",
            inset=("mons_dome", "The carved dome at the heart of Monserrate."),
            paras=[
                "In the 19th century Sintra became a pilgrimage for Romantic writers. Lord Byron came in 1809, still in his twenties, and called the place a glorious Eden. A few years later the whole of Europe was reading him.",
                "A short drive out of town, the English collector Sir Francis Cook built <b>Monserrate</b> in the 1850s and 1860s, a palace of lacy Moorish arches in a garden planted from every continent. And in the evenings of December the town lights up for <b>Sintra Mágica</b>, with music and light in the old streets.",
            ],
        )),
        ("mosaic", dict(
            label="Around the town", title="Sweets and secret corners",
            items=[("reg_forest", "The Regaleira from above, half hidden in its forest."), ("mons_hall", "Monserrate's arched gallery."), ("travesseiro", "Travesseiros and queijadas, Sintra's own pastries.")],
        )),
        ("timeline", None),
        ("qimg", dict(img="mouros", text="Lo! Cintra's glorious Eden intervenes, in variegated maze of mount and glen.", who="Lord Byron, Childe Harold's Pilgrimage, 1812")),
    ],
    timeline=[
        ("700s", "The Moors build a castle on the ridge above the town."),
        ("1400s", "King João I rebuilds the town palace. The magpie ceiling dates from his reign."),
        ("1809", "Lord Byron visits and puts Sintra into Childe Harold's Pilgrimage."),
        ("1840s", "King Ferdinand II begins Pena Palace on the highest peak."),
        ("1858", "Francis Cook begins building the Monserrate palace."),
        ("1890s", "Carvalho Monteiro buys the Regaleira. Building runs into the 1910s."),
        ("1995", "UNESCO lists the Cultural Landscape of Sintra as World Heritage."),
    ],
    sources=[
        ("Sintra National Palace (Wikipedia)", "https://en.wikipedia.org/wiki/Sintra_National_Palace"),
        ("Quinta da Regaleira (Wikipedia)", "https://en.wikipedia.org/wiki/Quinta_da_Regaleira"),
        ("Monserrate Palace (Wikipedia)", "https://en.wikipedia.org/wiki/Monserrate_Palace"),
        ("Pena Palace (Wikipedia)", "https://en.wikipedia.org/wiki/Pena_Palace"),
        ("Castle of the Moors (Wikipedia)", "https://en.wikipedia.org/wiki/Castle_of_the_Moors"),
        ("Cultural Landscape of Sintra (UNESCO)", "https://whc.unesco.org/en/list/723"),
        ("Byron, Childe Harold's Pilgrimage, Canto I", "https://en.wikipedia.org/wiki/Childe_Harold%27s_Pilgrimage"),
        ("Travesseiros, Visit Sintra", "https://visitsintra.travel/en/eat-drink/regional-flavours/travesseiros"),
    ],
),
# ------------------------------------------------------------------ 5
dict(
    id="05-obidos", n="5", day="Thursday 17 December", title="Óbidos, the queens' town",
    places="Porta da Vila · Rua Direita · Santa Maria · the walls · Vila Natal",
    intro="A walled town small enough to walk around in an hour, on the drive north to Porto. In December it becomes Vila Natal, a Christmas village inside the walls.",
    tl_title="Óbidos",
    pages=[
        ("spread", ("obidos_roofs", "The rooftops of Óbidos, with the castle at the far end of the walls.")),
        ("story", dict(
            img="obidos_gate", cap="The Porta da Vila, lined with 18th-century tiles.", title="A wedding present",
            inset=("obidos_walls", "The walls run right around the town."),
            paras=[
                "Afonso Henriques took Óbidos from the Moors in 1148, a year after Lisbon. It might have stayed a quiet hill fort, but in 1282 King Dinis married Isabel of Aragon and gave her the town as a wedding present. From then on Óbidos belonged to the queens of Portugal, and it stayed in their keeping until the 19th century.",
                "You come in through the <b>Porta da Vila</b>, a gate with a bend in it, so no army could charge straight through. Inside, it is lined with blue and white tiles, and on cold days someone is usually playing music under the arch.",
            ],
        )),
        ("hero", dict(
            img="obidos_night", label="After dark", title="Vila Natal",
            text="Each December the town turns itself into a Christmas village, with lights strung along the white lanes, rides and a market inside the walls. Walk up the Rua Direita with a cup of <b>ginja</b>, the sour cherry liqueur of Óbidos, served in a small chocolate cup that you eat when the ginja is gone.",
            insets=[("obidos_lamp", "A lane lit for the evening."), ("ginja", "A glass of ginja, with the cherries still in it."), ("obidos", "The Christmas market.")],
        )),
        ("story", dict(
            img="obidos_church", cap="Santa Maria, its walls covered in tiles.", title="A royal wedding and a town of books",
            inset=("obidos_books", "A bookshop inside the old church of Santiago."),
            paras=[
                "In the little church of <b>Santa Maria</b>, in 1441, a ten-year-old King Afonso V married his cousin Isabel, who was eight. Its walls are covered from floor to ceiling in 17th-century tiles, and it is one of the loveliest small churches in the country.",
                "Today Óbidos lives on books. Bookshops have opened in a church and in the old market, and in 2015 UNESCO named it a City of Literature. Look out for the work of <b>Josefa de Óbidos</b>, who grew up here in the 1600s and became one of Portugal's great Baroque painters.",
            ],
        )),
        ("hero", dict(
            img="aqueduct", label="Water for the queens", title="Queen Catherine's aqueduct",
            text="The queens looked after their town. In the 16th century Catherine of Austria, wife of João III, paid for an aqueduct about three kilometers long to bring water to the fountains. You will pass under its arches on the way in, and from the top of the walls you can follow it across the fields.",
            insets=[("obidos_castle", "The castle, now part hotel."), ("obidos_wallwalk", "The walk along the top of the walls."), ("obidos_lane", "Whitewash, blue and yellow, the colors of the town.")],
        )),
        ("timeline", None),
        ("qimg", dict(img="obidos_bell", text="In 1282 a king gave his bride a town, and for five hundred years it belonged to the queens.", who="")),
    ],
    timeline=[
        ("1148", "Afonso Henriques takes Óbidos from the Moors."),
        ("1282", "King Dinis gives the town to Queen Isabel as a wedding gift."),
        ("1441", "Afonso V marries his cousin Isabel in the church of Santa Maria."),
        ("1500s", "Queen Catherine of Austria builds the aqueduct."),
        ("1630s", "The painter Josefa de Óbidos is born in Seville and grows up here."),
        ("1834", "The queens' estate is dissolved."),
        ("2015", "UNESCO names Óbidos a City of Literature."),
    ],
    sources=[
        ("Óbidos, Portugal (Wikipedia)", "https://en.wikipedia.org/wiki/%C3%93bidos,_Portugal"),
        ("Castle of Óbidos (Wikipedia)", "https://en.wikipedia.org/wiki/Castle_of_%C3%93bidos"),
        ("Church of Santa Maria, Óbidos (Wikipedia)", "https://en.wikipedia.org/wiki/Church_of_Santa_Maria_(%C3%93bidos)"),
        ("Óbidos tourism office", "https://turismo.obidos.pt/en/the-town/"),
        ("Josefa de Óbidos (Wikipedia)", "https://en.wikipedia.org/wiki/Josefa_de_%C3%93bidos"),
    ],
),
# ------------------------------------------------------------------ 6
dict(
    id="06-porto", n="6", day="Friday 18 December, morning", title="Porto, the city that gave Portugal its name",
    places="Ribeira · Dom Luís I Bridge · Sé · São Bento · Rua das Flores · Clérigos · Aliados",
    intro="The tuk-tuk collects you from the hotel at half past nine. Porto is built of granite and stacked up a steep hill, and the morning climbs from the river to the cathedral and the tiled station.",
    tl_title="Porto",
    pages=[
        ("spread", ("porto_water", "Porto from the water, climbing up from the Ribeira.")),
        ("story", dict(
            img="ribeira_eve", cap="The Ribeira in the evening, with the bridge beyond.", title="Portus Cale",
            inset=("rabelo_sail", "A rabelo boat on the Douro."),
            paras=[
                "The Romans called the little port at the mouth of the Douro <b>Portus Cale</b>. The name spread to the county around it, and from there to the whole country: Portugal. The <b>Ribeira</b>, the riverfront of tall, narrow, painted houses, has been the heart of it ever since.",
                "People from Porto are nicknamed the <b>tripeiros</b>, the tripe-eaters. The story goes that in 1415, when Prince Henry the Navigator, a son of this city, fitted out the fleet to sail for Ceuta, the people gave all their meat to the ships and kept only the tripe. They still cook it, with white beans, and they are still proud of it.",
            ],
        )),
        ("hero", dict(
            img="bridge", label="Iron over the river", title="The Dom Luís I Bridge",
            text="It opened in 1886, a single iron arch 172 meters across, designed by Théophile Seyrig, who had once been Gustave Eiffel's partner. The lower deck joins the two riverbanks. The upper deck, forty-five meters up, joins the hilltops, and today the Metro rolls across it beside the people on foot.",
            insets=[("bridge_deck", "The upper deck, with the Metro rails."), ("funicular", "The Guindais funicular, climbing from the river to the upper town.")],
        )),
        ("diagram", None),
        ("story", dict(
            img="saobento", cap="Jorge Colaço's tiles in São Bento station.", title="Twenty thousand tiles",
            inset=("saobento_frieze", "A procession in colored tiles runs along the top."),
            paras=[
                "Step into <b>São Bento</b> station and stop. The entrance hall is covered with blue and white tiles, some twenty thousand of them by the usual count, painted by Jorge Colaço between 1905 and 1916. They show battles and royal weddings, and lower down, country people at the harvest and the fair.",
                "The station stands where a Benedictine convent once was, which is why it carries the name of Saint Benedict. Trains still leave from the platforms behind, but most people come for the walls.",
            ],
        )),
        ("mosaic", dict(
            label="From the tuk-tuk", title="The upper town",
            intro="From the station the tuk-tuk zigzags through the old town, past a chapel wrapped in tiles and a street that has kept its name for five hundred years.",
            items=[("se_cloister", "The cathedral cloister and its 18th-century tiles."), ("almas", "The Capela das Almas, tiled in 1929."), ("flores", "Rua das Flores, opened in the 1520s."), ("clerigos_tower", "The Clérigos Tower, over 200 steps to the top.")],
        )),
        ("hero", dict(
            img="lello", label="Books again", title="The red staircase",
            text="Livraria Lello has sold books since 1906 behind a white neo-Gothic front on the Rua das Carmelitas. Inside, a crimson staircase curls up through the middle of the shop under a stained-glass ceiling, and the line to see it often runs down the street. Go early, or simply admire it from the door.",
            insets=[("lello_front", "The neo-Gothic front of Livraria Lello.")],
        )),
        ("hero", dict(
            img="porto_tree", label="Christmas in Porto", title="The Avenida dos Aliados",
            text="At the top of the old town the Avenida dos Aliados runs up to City Hall and its clock tower, and this is where Porto puts its Christmas tree. Nearby, the Bolhão market, restored and reopened in 2022, is a good place to see the city shop for its holiday table.",
            insets=[("bolhao", "Inside the Bolhão market."), ("porto_from_clerigos", "The cathedral on its hill, seen from the Clérigos."), ("se_porto", "The Sé, part church and part fortress.")],
        )),
        ("timeline", None),
        ("qimg", dict(img="douro_night", text="Coimbra sings, Braga prays, Lisbon shows off, and Porto works.", who="A Portuguese saying")),
    ],
    timeline=[
        ("1100s", "The Romanesque Sé is begun on the highest point of the old town."),
        ("1394", "Prince Henry the Navigator is born in Porto."),
        ("1415", "Porto supplies the fleet for Ceuta, and the city earns the name tripeiros."),
        ("1763", "Nicolau Nasoni finishes the Clérigos Tower."),
        ("1886", "The Dom Luís I Bridge opens across the Douro."),
        ("1916", "São Bento station is inaugurated with its tile panels."),
        ("1996", "UNESCO lists the historic center of Porto."),
    ],
    sources=[
        ("Porto (Wikipedia)", "https://en.wikipedia.org/wiki/Porto"),
        ("Historic Centre of Oporto (UNESCO)", "https://whc.unesco.org/en/list/755"),
        ("Dom Luís I Bridge (Wikipedia)", "https://en.wikipedia.org/wiki/Dom_Lu%C3%ADs_I_Bridge"),
        ("São Bento railway station (Wikipedia)", "https://en.wikipedia.org/wiki/S%C3%A3o_Bento_railway_station"),
        ("Clérigos Church and Tower (Wikipedia)", "https://en.wikipedia.org/wiki/Cl%C3%A9rigos_Church"),
        ("Capela das Almas (Wikipedia)", "https://en.wikipedia.org/wiki/Capela_das_Almas"),
        ("Bolhão Market (Wikipedia)", "https://en.wikipedia.org/wiki/Bolh%C3%A3o_Market"),
        ("Guindais Funicular (Wikipedia)", "https://en.wikipedia.org/wiki/Guindais_Funicular"),
        ("Henry the Navigator (Wikipedia)", "https://en.wikipedia.org/wiki/Prince_Henry_the_Navigator"),
    ],
),
# ------------------------------------------------------------------ 7
dict(
    id="07-gaia", n="7", day="Friday 18 December, afternoon", title="Gaia and the story of port",
    places="Cais de Gaia · the port lodges · Serra do Pilar · WOW",
    intro="Across the bridge, on the south bank, the hillside is covered in the long roofs of the port lodges. The wine is made far up the Douro valley, but it comes here to grow old.",
    tl_title="Port and Gaia",
    pages=[
        ("spread", ("bridge_rabelos", "Rabelo boats moored below the bridge, with Porto on the far bank.")),
        ("story", dict(
            img="cellar", cap="Port aging in a Gaia lodge.", title="Wine for the English",
            inset=("barrels_num", "Each cask is numbered and chalked."),
            paras=[
                "Port comes from the steep terraces of the Douro valley, about a hundred kilometers inland. Grape brandy is added before the wine has finished fermenting, which stops it short and leaves it strong and sweet. The English made it famous. When their wars with France cut off French wine, they turned to Portugal, and the <b>Methuen Treaty</b> of 1703 gave Portuguese wine easy terms in England.",
                "In 1756 the Marquis of Pombal drew a line around the Douro vineyards and put a company in charge of them. It is one of the oldest regulated wine regions in the world.",
            ],
        )),
        ("hero", dict(
            img="barrels_aisle", label="The lodges", title="Down the river by rabelo",
            text="For centuries the young wine came down the Douro on <b>rabelos</b>, flat-bottomed boats with one square sail and a long oar for steering through the rapids. In Gaia it rested in the lodges, where the cool, damp air off the river ages it slowly. The English names over the doors, Taylor's, Croft, Graham's and Sandeman, are a record of that trade.",
            insets=[("rabelo_old", "A rabelo loaded with casks, in an old photograph."), ("sandeman", "Sandeman's caped Don on the quay."), ("lodge_roofs", "The long roofs of the lodges.")],
        )),
        ("full", ("douro_valley", "The Douro valley, where the grapes for port are grown on terraces cut into the slopes.")),
        ("story", dict(
            img="gaia_night", cap="The lodges of Gaia, lit up at night.", title="A wine quarter on the hill",
            inset=("serra_pilar", "The Serra do Pilar monastery above the bridge."),
            paras=[
                "<b>WOW</b>, short for World of Wine, opened in 2020 in a group of old lodges on the hill. It is a whole quarter of museums, on wine and cork, on chocolate and on the story of Porto, with terraces that look back across the river to the Ribeira.",
                "High above the bridge stands the round church of the <b>Serra do Pilar</b>. In 1809 Wellington used the hill to watch the French in Porto before crossing the river and driving them out. Ride the cable car along the quay as the light goes and the whole of Porto turns gold across the water.",
            ],
        )),
        ("mosaic", dict(
            label="Along the quay", title="An afternoon in Gaia",
            items=[("gaia", "Porto and Gaia face each other across the Douro."), ("gaia_cable", "The cable car over the lodge roofs."), ("rabelo", "Rabelo boats at the Gaia quay."), ("wow", "A cellar door in Vila Nova de Gaia.")],
        )),
        ("hero", dict(
            img="xmas_gaia_sunset", label="Christmas on the Douro", title="Boas festas from Gaia",
            text="In December, Gaia hangs its own greeting under the iron arch of the bridge, and a tree of lights stands on the riverside terrace. Come out of the lodges at the end of the afternoon and the sky over the Douro can turn the color of a ruby port, with Porto's lights coming on one by one across the water.",
            insets=[("xmas_gaia_festas", "Gaia Boas Festas, beneath the Dom Luís I bridge."), ("xmas_gaia_river", "A winter sunset over the river and the lodge roofs.")],
        )),
        ("timeline", None),
        ("qimg", dict(img="rabelo_sail_old", text="The wine is born in the Douro, and it grows old in Gaia.", who="")),
    ],
    timeline=[
        ("1386", "The Treaty of Windsor seals the English alliance and the trade that follows."),
        ("1703", "The Methuen Treaty opens England to Portuguese wine."),
        ("1756", "Pombal demarcates the Douro wine region."),
        ("1809", "Wellington crosses the Douro and takes Porto back from the French."),
        ("1800s", "Rabelo boats carry the casks down the Douro to Gaia."),
        ("2001", "UNESCO lists the Alto Douro wine region."),
        ("2020", "WOW opens in the old lodges of Gaia."),
    ],
    sources=[
        ("Port wine (Wikipedia)", "https://en.wikipedia.org/wiki/Port_wine"),
        ("Methuen Treaty (Wikipedia)", "https://en.wikipedia.org/wiki/Methuen_Treaty"),
        ("Alto Douro Wine Region (UNESCO)", "https://whc.unesco.org/en/list/1046"),
        ("Rabelo boat (Wikipedia)", "https://en.wikipedia.org/wiki/Rabelo_boat"),
        ("Second Battle of Porto (Wikipedia)", "https://en.wikipedia.org/wiki/Second_Battle_of_Porto"),
        ("Monastery of Serra do Pilar (Wikipedia)", "https://en.wikipedia.org/wiki/Monastery_of_Serra_do_Pilar"),
        ("WOW, about us", "https://www.wow.pt/en/about-us"),
    ],
),
# ------------------------------------------------------------------ 8
dict(
    id="08-bucaco", n="8", day="Saturday 19 December", title="Buçaco, the walled forest",
    places="Mata Nacional do Buçaco · Convento de Santa Cruz · Via Sacra · Fonte Fria · the Palace",
    intro="On the drive south from Porto, a mountain covered in trees that barefoot monks walled in four hundred years ago. A walk in the forest, then lunch in a palace built for a king who never got to use it.",
    tl_title="Buçaco",
    pages=[
        ("spread", ("bussaco", "The Palace in the Buçaco forest.")),
        ("story", dict(
            img="convento", cap="The Carmelite convent, lined with cork and pebbles.", title="The barefoot friars",
            inset=("viasacra", "One of the Via Sacra chapels along the forest paths."),
            paras=[
                "In 1628 the Discalced Carmelites, an order of barefoot friars who wanted to live as hermits, were given this mountain. They built a small convent, lined it with cork to keep out the cold, and put a wall around the whole forest. A papal decree of 1622 kept women out.",
                "Inside the wall the friars planted trees from all over the world, among them a cypress from Mexico that came to be called the cedar of Buçaco. Later they laid out a <b>Via Sacra</b>, the Way of the Cross, with a small chapel for each station along the paths. The convent closed in 1834, when the religious orders were abolished.",
            ],
        )),
        ("hero", dict(
            img="bussacoforest", label="The walk", title="Inside the wall",
            text="Within a few steps the light turns green and the air goes still. Paths wind uphill past chapels and hermit cells to the Cruz Alta, the high cross, where on a clear day you can see far across the country. Downhill, the water of the <b>Fonte Fria</b> tumbles down a long stone stair into a pool.",
            insets=[("fonte_moss", "The Fonte Fria, a staircase of spring water."), ("tree_fern", "Tree ferns in the Vale dos Fetos, the valley of ferns."), ("bussaco_map", "An old map of the walled forest.")],
        )),
        ("story", dict(
            img="battle", cap="The Battle of Buçaco, 1810, in a period print.", title="Wellington on the ridge",
            inset=("cruz_view", "The view from the Cruz Alta, along the ridge the armies fought over."),
            paras=[
                "On 27 September 1810 the quiet forest heard cannon. A British and Portuguese army under the Duke of Wellington held the ridge against Napoleon's army under Marshal Masséna. The French lost thousands of men climbing the slopes.",
                "Wellington then pulled back south to the Lines of Torres Vedras, a chain of forts above Lisbon that he had been building in secret. The French reached them, could not get through, and spent a hungry winter before they turned for home.",
            ],
        )),
        ("hero", dict(
            img="bussaco_pond", label="Lunch", title="A palace without a king",
            text="Late in the 1880s the royal family began a hunting palace beside the old convent, designed by Luigi Manini, who would go on to build the Regaleira in Sintra. It is a riot of carved stone in the style of the Age of Discovery, its walls lined with tiles of Portuguese history. The monarchy fell in 1910, before the royals could enjoy it, and since 1917 it has been a hotel.",
            insets=[("bussaco_arch", "Carved stone arches on the palace."), ("bussaco_gallery", "A gallery of tile panels and carved columns."), ("bussaco_design", "Manini's design for a building at the Coimbra Gate, around 1889.")],
        )),
        ("timeline", None),
        ("qimg", dict(img="bussaco_mist", text="A forest kept behind walls by barefoot monks, a battlefield, and a palace for a king.", who="")),
    ],
    timeline=[
        ("1622", "A papal decree forbids women to enter the forest."),
        ("1628", "The Carmelites receive the forest and build their convent."),
        ("Late 1600s", "The Via Sacra chapels are built along the forest paths."),
        ("1810", "Battle of Buçaco, 27 September."),
        ("1834", "Religious orders are abolished. The forest passes to the state."),
        ("Late 1880s", "Work begins on the royal palace, designed by Luigi Manini."),
        ("1917", "The palace opens as a hotel."),
    ],
    sources=[
        ("Buçaco Forest (Wikipedia)", "https://en.wikipedia.org/wiki/Bu%C3%A7aco_Forest"),
        ("Convent of Santa Cruz do Buçaco (Wikipedia)", "https://en.wikipedia.org/wiki/Convento_de_Santa_Cruz_do_Bu%C3%A7aco"),
        ("Buçaco Palace (Wikipedia)", "https://en.wikipedia.org/wiki/Bu%C3%A7aco_Palace"),
        ("Battle of Bussaco (Wikipedia)", "https://en.wikipedia.org/wiki/Battle_of_Bu%C3%A7aco"),
        ("Lines of Torres Vedras (Wikipedia)", "https://en.wikipedia.org/wiki/Lines_of_Torres_Vedras"),
        ("Palace Hotel, Mealhada municipality", "https://invest.cm-mealhada.pt/en/palace"),
    ],
),
# ------------------------------------------------------------------ 9
dict(
    id="09-avelar", n="9", day="Sunday 20 December", title="Home: Avelar and the hills of the interior",
    places="Avelar · Ansião · Figueiró dos Vinhos · Fragas de São Simão",
    intro="A slow day at home. The farm, a fire, and a walk to a river gorge in the hills nearby. This is the Portugal most visitors never see.",
    tl_title="Avelar and the hills",
    pages=[
        ("spread", ("fragas", "The Fragas de São Simão, where the Ribeira de Alge cuts through the ridge.")),
        ("story", dict(
            img="avelar", cap="The Largo do Pelourinho in Avelar.", title="A town with a stone pillar",
            inset=("figueiro", "The parish church of Figueiró dos Vinhos."),
            paras=[
                "Avelar was once a town in its own right, with its own council and a <b>pelourinho</b>, the stone pillar that marked a place with a royal charter and its own justice. It lost that status in 1836, and since 1895 it has belonged to Ansião, in the district of Leiria. The pillar still stands in the square.",
                "These hills are the <b>Pinhal Interior</b>, the inland pine country. For centuries families here lived from small farms and olive groves, from tapping pines for resin and from the forest itself, and many villages were built of schist, the dark, layered stone of the hills.",
            ],
        )),
        ("hero", dict(
            img="fragas_walk", label="A walk", title="The Fragas de São Simão",
            text="Near Figueiró dos Vinhos the river has cut straight through a ridge of quartzite, leaving tall rock walls over a green pool. Wooden walkways now follow the water up to Casal de São Simão, a one-street village of schist houses brought back to life by people who loved it. Close by is the chapel of São Simão, which the municipality dates to 1458.",
            insets=[("walkway", "The wooden walkways along the river."), ("xisto_house", "A schist house in Casal de São Simão.")],
        )),
        ("mosaic", dict(
            label="At home", title="Winter in the pine country",
            intro="December is the end of the olive harvest here, when the nets come off the trees and the new oil goes to the press. In the evening there is always a fire.",
            items=[("pines", "Maritime pines, the trees that gave the region its name."), ("olive", "Olives on the branch, ready for picking.")],
        )),
        ("timeline", None),
        ("quote", ("The best Christmas fire is the one you light at home.", "")),
    ],
    timeline=[
        ("1458", "The date given for the chapel of São Simão near the Fragas."),
        ("1836", "Avelar loses its status as a town and its own council."),
        ("1895", "Avelar becomes part of the municipality of Ansião."),
        ("Today", "The Fragas are linked to the village by wooden walkways."),
    ],
    sources=[
        ("Avelar (Wikipedia)", "https://en.wikipedia.org/wiki/Avelar"),
        ("Fragas de São Simão walkways, Aldeias do Xisto", "https://aldeiasdoxisto.pt/en/xistopedia/fragas-de-sao-simao-walkways"),
        ("Casal de São Simão, Aldeias do Xisto", "https://www.aldeiasdoxisto.pt/en/villages/lousa/casal-de-sao-simao"),
        ("Fragas de São Simão leaflet, Figueiró dos Vinhos municipality", "https://www.cm-figueirodosvinhos.pt/images/turismo/guias_turisticos/Folheto_Fragas_Sao_Simao.pdf"),
    ],
),
# ------------------------------------------------------------------ 10
dict(
    id="10-baixa-fado", n="10", day="Monday 21 December", title="The earthquake city, and fado",
    places="Baixa Pombalina · Largo do Carmo · Alfama",
    intro="Back in Lisbon for the last night. An afternoon in the downtown that was rebuilt from rubble, then dinner and fado in Alfama.",
    tl_title="Earthquake and fado",
    pages=[
        ("spread", ("baixa_dusk", "The Baixa at dusk, its straight streets running down to the river.")),
        ("story", dict(
            img="quake", cap="The earthquake and tsunami, in a period engraving.", title="1 November 1755",
            inset=("quake_model", "A model of Lisbon before 1755."),
            paras=[
                "On the morning of All Saints' Day, while the churches were full, one of the strongest earthquakes in European history struck Lisbon. Candles toppled and fires burned for days, and a tsunami swept up the river into the lower town. Estimates of the dead in Lisbon run from about 30,000 to 50,000.",
                "The shock went far beyond Portugal. How could a loving God strike a city at prayer on a holy day? Voltaire wrote a poem about it, and later mocked easy optimism in <i>Candide</i>. Many historians count it as the first disaster to be studied scientifically.",
            ],
        )),
        ("hero", dict(
            img="carmo", label="The church that kept its wounds", title="The Carmo, open to the sky",
            text="The great Gothic church of the Carmo, high above the Baixa, lost its roof that morning and was never given another. Its bare arches have stood against the sky for more than 250 years, a memorial the city chose to keep. Today it holds a small archaeological museum.",
            insets=[("carmo_arches", "The Carmo's arches over the rooftops."), ("santajusta_carmo", "The Santa Justa lift and the Carmo ruins behind it.")],
        )),
        ("story", dict(
            img="comercio_air", cap="Praça do Comércio, rebuilt as a great open square on the river.", title="Bury the dead, care for the living",
            inset=("pombal", "The Marquis of Pombal, painted by Louis-Michel van Loo."),
            paras=[
                "The king's chief minister, Sebastião José de Carvalho e Melo, later the <b>Marquis of Pombal</b>, took charge. His engineers, Manuel da Maia, Eugénio dos Santos and Carlos Mardel, swept away the medieval tangle and drew the Baixa as a grid of straight streets with matching buildings.",
                "Inside the walls they built the <b>gaiola</b>, a cage of crossed timber meant to flex when the ground shook again. Models of it were reportedly tested by having soldiers march around them to shake the ground. It is one of the earliest earthquake-resistant designs anywhere.",
            ],
        )),
        ("diagram", None),
        ("story", dict(
            img="fado", cap="A fado house in Alfama.", title="Saudade",
            inset=("guitar", "The Portuguese guitar, with its twelve strings."),
            paras=[
                "Fado grew up in the early 1800s in the taverns of Mouraria and Alfama, among sailors and dockworkers. Its first legend was Maria Severa, who died in 1846, and its queen was Amália Rodrigues, who sang it to the whole world.",
                "A singer stands, often dressed in black. Beside her sit a classical guitar and the teardrop-shaped Portuguese guitar. The songs are about the sea and lost love and fate, about <b>saudade</b>, a longing for something or someone absent, a word with no exact English match. When the singing starts the room goes silent, and you will understand why.",
            ],
        )),
        ("hero", dict(
            img="alfama_dusk", label="The last night", title="Dinner and fado in Alfama",
            text="Fado houses keep the lights low and ask for quiet while the music plays. Between sets, food and wine come back to the tables and the talk starts again. In 2011 UNESCO added fado to its list of the Intangible Cultural Heritage of Humanity.",
            insets=[("amalia", "Amália Rodrigues, the queen of fado, painted on a Lisbon wall.")],
        )),
        ("timeline", None),
        ("quote", ("Bury the dead and care for the living.", "Attributed to the Marquis of Pombal, 1755")),
    ],
    timeline=[
        ("1389", "The Carmo convent is founded."),
        ("1755", "The earthquake, tsunami and fire, 1 November."),
        ("1758", "The rebuilding plan for the Baixa is approved."),
        ("1840s", "Maria Severa sings in Mouraria and becomes fado's first star."),
        ("1920", "Amália Rodrigues, the 'Queen of Fado', is born in Lisbon."),
        ("1999", "Amália dies. Portugal declares three days of national mourning."),
        ("2011", "UNESCO inscribes fado as Intangible Cultural Heritage."),
    ],
    sources=[
        ("1755 Lisbon earthquake (Wikipedia)", "https://en.wikipedia.org/wiki/1755_Lisbon_earthquake"),
        ("Carmo Convent, Lisbon (Wikipedia)", "https://en.wikipedia.org/wiki/Carmo_Convent_(Lisbon)"),
        ("Pombaline style (Wikipedia)", "https://en.wikipedia.org/wiki/Pombaline_style"),
        ("Marquis of Pombal (Wikipedia)", "https://en.wikipedia.org/wiki/Sebasti%C3%A3o_Jos%C3%A9_de_Carvalho_e_Melo,_1st_Marquis_of_Pombal"),
        ("Fado, urban popular song of Portugal (UNESCO)", "https://ich.unesco.org/en/RL/fado-urban-popular-song-of-portugal-00563"),
        ("Amália Rodrigues (Wikipedia)", "https://en.wikipedia.org/wiki/Am%C3%A1lia_Rodrigues"),
    ],
),
# ------------------------------------------------------------------ 11
dict(
    id="11-nata", n="11", day="Tuesday 22 December", title="One last pastel de nata",
    places="Chiado · Belém and the monks of Jerónimos",
    intro="Before the airport, a custard tart still warm from the oven. It is the most famous thing Portugal bakes, and it began with monks.",
    tl_title="The pastel de nata",
    pages=[
        ("spread", ("jeronimos_front", "The cloister of the Jerónimos Monastery in Belém, built on the wealth of the spice route.")),
        ("story", dict(
            img="belem_tower", cap="The Tower of Belém, guarding the mouth of the Tagus.", title="The monks' recipe",
            inset=("jeronimos_facade", "The great south door of the Jerónimos."),
            paras=[
                "King Manuel I began the <b>Jerónimos Monastery</b> in 1501, near the beach where Vasco da Gama had set out for India, and paid for it with pepper and cinnamon. Its monks used egg whites to starch their linen, and a convent kitchen with too many yolks makes sweets. The custard tart was one of them.",
                "In 1834 the religious orders were dissolved and the monks lost their home. Someone from the monastery began selling the tarts at a sugar refinery next door, and in 1837 a bakery opened there to make them. It still follows the original recipe, kept secret ever since.",
            ],
        )),
        ("hero", dict(
            img="nata", label="The last morning", title="Warm, with cinnamon",
            text="The tarts from the old bakery in Belém are called <b>pastéis de Belém</b>. Everywhere else they are <b>pastéis de nata</b>. Eat yours the Lisbon way, warm, with a shake of cinnamon and sugar and a bica on the side. Then it is time to go home, with a suitcase heavier than when you came.",
            insets=[("belem", "The original Belém bakery, open since 1837.")],
        )),
        ("timeline", None),
        ("quote", ("Até breve. See you soon.", "")),
    ],
    timeline=[
        ("1501", "Manuel I begins the Jerónimos Monastery in Belém."),
        ("1519", "The Tower of Belém is finished on the river."),
        ("1834", "Religious orders are abolished. The monks leave."),
        ("1837", "The Belém bakery opens and sells the monks' tarts."),
        ("1983", "UNESCO lists the Jerónimos Monastery and the Tower of Belém."),
        ("2011", "The pastel de nata is voted one of the Seven Wonders of Portuguese Gastronomy."),
    ],
    sources=[
        ("Pastel de nata (Wikipedia)", "https://en.wikipedia.org/wiki/Pastel_de_nata"),
        ("Jerónimos Monastery (Wikipedia)", "https://en.wikipedia.org/wiki/Jer%C3%B3nimos_Monastery"),
        ("Belém Tower (Wikipedia)", "https://en.wikipedia.org/wiki/Bel%C3%A9m_Tower"),
        ("Monastery of the Hieronymites and Tower of Belém (UNESCO)", "https://whc.unesco.org/en/list/263"),
    ],
),
]

CLOSING = [
    "These pages are for what happened. Photos, ticket stubs, a pressed leaf from Buçaco, a sugar packet from a café. Drop pictures into the memories folder for each chapter and the book fills itself in.",
]
