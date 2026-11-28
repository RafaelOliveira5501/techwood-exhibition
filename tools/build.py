"""Generates the static exhibition pages into /mnt/project-files/website/."""
import html, os

OUT = "/mnt/project-files/website"
TITLE = "Cleared Twice"
SUB = "Techwood Homes and the land next to Georgia Tech, 1930s to today"

NAV = [
    ("index.html", "Home"),
    ("exhibit-1.html", "1. The Promise"),
    ("exhibit-2.html", "2. The Decline"),
    ("exhibit-3.html", "3. The Olympics"),
    ("exhibit-4.html", "4. Today"),
    ("works-cited.html", "Works Cited"),
]

def page(fname, title, body, desc):
    items = "\n".join(
        f'          <li><a href="{h}"{" aria-current=\"page\"" if h == fname else ""}>{t}</a></li>'
        for h, t in NAV)
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{html.escape(desc)}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,600;1,6..72,400&family=Public+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>
  <header class="site-header">
    <div class="page">
      <a class="logo" href="index.html">{TITLE}</a>
      <nav class="site-nav" aria-label="Exhibition">
        <ol>
{items}
        </ol>
      </nav>
    </div>
  </header>
  <main id="main">
{body}
  </main>
  <footer class="site-footer">
    <div class="page">
      <p>A digital exhibition by Rafael Oliveira, Judson Hand, Ashmit Kachhawa, and Yassir Ahmed for ENGL 1101 at Georgia Tech, Fall 2026. Proposed for Georgia Tech Library Archives and Special Collections.</p>
    </div>
  </footer>
</body>
</html>
"""

def paras(ps, indent="          "):
    return "\n".join(f"{indent}<p>{p}</p>" for p in ps)

def exhibit(n, era, title, quote, cite, context, stat, image, credit, alt, shows, leaves,
            question, nxt, sources, note=None):
    if image:
        img = (f'<a href="images/{image}" title="Open the full-size image">'
               f'<img src="images/{image}" alt="{html.escape(alt)}"></a>')
        credit = credit + " Select the image to see it full size."
    else:
        img = f'<div class="missing" role="img" aria-label="{html.escape(alt)}">Image still to add: {html.escape(alt)}</div>'
    nxt_html = f'<p><a href="{nxt[0]}">Continue to {nxt[1]}</a></p>' if nxt else ""
    srcs = "\n".join(f"          <li>{s}</li>" for s in sources)
    note_html = f'\n        <p class="todo">{note}</p>' if note else ""
    body = f"""    <div class="page">
      <section class="opener">
        <p class="where">Exhibit {n} of 4, {era}</p>
        <h1>{title}</h1>
        <blockquote class="voice">
          <p>{quote}</p>
          <cite>{cite}</cite>
        </blockquote>{note_html}
      </section>

      <div class="reading{" portrait" if image and image.endswith(".jpg") else ""}">
      <section class="artifact" aria-label="The artifact">
        <figure>
          <div class="crop{" narrow" if image and image.endswith(".jpg") else ""}">{img}</div>
          <figcaption>{credit}</figcaption>
        </figure>
      </section>

      <section class="lens" aria-label="Reading the image">
        <div class="shows">
          <h2>What it shows</h2>
{paras(shows)}
        </div>
        <div class="leaves">
          <h2>What it leaves out</h2>
{paras(leaves)}
        </div>
      </section>
      </div>

      <section class="story" aria-labelledby="story">
        <div>
          <h2 id="story">The story</h2>
{paras(context)}
        </div>
        <aside class="figure-note" aria-label="Key number">
          <span class="big">{stat[0]}</span>
          <p>{stat[1]}</p>
          <span class="cite">{stat[2]}</span>
        </aside>
      </section>
    </div>

    <section class="bridge" aria-label="Question for the next exhibit">
      <div class="page">
        <p class="ask">{question}</p>
        {nxt_html}
      </div>
    </section>

    <section class="sources" aria-labelledby="src">
      <div class="page">
      <h2 id="src">Sources for this exhibit</h2>
      <ul>
{srcs}
      </ul>
      <p class="small">Full citations are on the <a href="works-cited.html">Works Cited</a> page.</p>
      </div>
    </section>"""
    return page(f"exhibit-{n}.html", f"Exhibit {n}: {title} | {TITLE}", body,
                f"Exhibit {n} of {TITLE}: {title}.")


# ---------- Exhibit 1 ----------
e1 = exhibit(
    1, "1930s", "The Promise",
    "&ldquo;Techwood Homes is more than decent housing in beautiful surroundings made available to persons who have never known of their own experience of what a home could be.&rdquo;",
    "Horatio Hackett, PWA housing division director (1936)",
    [
        "Long before Techwood Homes, an impoverished neighborhood existed in its place known as Tanyard Bottom. Also known as Techwood Flats, it was a slum community for low-income white and African American families, consisting mainly of wooden shacks that lacked basic utilities such as electricity or plumbing. Existing for over 50 years, these slums would be destroyed in favor of building a new and renovated housing project, which would then be called Techwood Homes.",
        "However, despite claiming that the project was intended to improve the living conditions of the &ldquo;families who have never had real homes&rdquo;, evidence suggests that these impoverished people were displaced in favor of already working-class citizens due to strict income screening requirements. Additionally, only white families were allowed to live in Techwood Homes, despite the slums originally consisting of almost 30% African Americans. Furthermore, although more than 1,600 families were displaced from the slums, only 604 other families were reintegrated into the project.",
        "Many aspects are believed to be the actual motives behind the building of Techwood Homes. One of them was that nearby developers wished to clear the area of poverty and slum-like appearances, believing it would raise the price of commercial property they owned nearby. Racial segregation was another important factor; by clearing the slums, they would be able to properly segregate African American families from the whites. Moreover, many believed the conditions of Tanyard Bottom invited mass crime and disease. Thus, through its demolition, they would be able to &ldquo;force&rdquo; such conditions to the outskirts of the city.",
    ],
    ("604", "white families moved into Techwood Homes, after more than 1,600 families were pushed out of Tanyard Bottom.", "(Holliman)"),
    "e1-kitchen.png",
    "Photograph by Charles F. Palmer, Federal Administration Section for Public Works.",
    "A 1930s promotional photograph: a woman in a bright, modern Techwood Homes kitchen reaches into an upper cabinet, with a stove, sink and cabinets around her",
    ["This photograph was showcased in promotional material such as magazines throughout the city to promote Techwood Homes. The image focuses on the concept of the walk-in kitchen as a sign of modernism and hygiene. But more importantly, it aimed to highlight the &ldquo;newly found&rdquo; economic prosperity granted to those who previously lived in the slums."],
    ["In reality, however, many believe this was a cover-up for all the impoverished families who were displaced as a result of the project. Palmer once called the place a &ldquo;human garbage dump, a slum&rdquo;. Some believe he pushed for its demolition to increase the prices of his real estate nearby."],
    "If this was the promise, who decided when it had failed?",
    ("exhibit-2.html", "Exhibit 2: The Decline"),
    [
        'Hackett, Horatio B. Dedication address for Techwood Homes, Public Works Administration, 1936.',
        'Holliman, Irene V. &ldquo;Techwood Homes.&rdquo; <a href="https://www.georgiaencyclopedia.org/articles/arts-culture/techwood-homes/">New Georgia Encyclopedia</a>.',
        '<a href="https://www.atlantahousing.org/about-us/ah-history/">Atlanta Housing, &ldquo;AH History&rdquo;</a>',
        '<a href="https://sites.gsu.edu/historyofourstreets/2022/04/11/techwood-homes/">&ldquo;Techwood Homes,&rdquo; History of Our Streets, Georgia State University</a>',
        '<a href="https://www.atlhousing.org/techwood-before-after">Atlanta Housing Interplay, &ldquo;Techwood Before and After&rdquo;</a>',
    ],
)

# ---------- Exhibit 2 ----------
e2 = exhibit(
    2, "1960s to 1980s", "The Decline",
    "&ldquo;a dangerous, rundown public-housing project infested with crack dealers, afflicted with bad plumbing and home to 1,200 residents trapped in poverty.&rdquo;",
    "The Washington Post (Parker, 1991)",
    [
        "Despite the initial controversy associated with Techwood Homes, for years it stood as a strong symbol of stability for mid-income families. However, a series of federal decisions would change the fate of the area, but not in the way many expected. In the year 1949, U.S. Congress passed the Housing Act, which enforced a maximum income limit for those living in government housing. In other words, all those whose salaries exceeded the limit were evicted from Techwood Homes, resulting in lower-class tenants taking their place (Congressional Quarterly 1949). This came after immense pressure from real estate brokers to prevent public housing from serving working and middle-class families (Truman 1949).",
        "Furthermore, the Brooke Amendment was passed in the year 1969, which placed a cap on the rent of public housing equal to 25% of a tenant&rsquo;s income (Shared Humanity Project). This resulted in a heavier burden to maintain public housing projects such as Techwood Homes. Finally, the Omnibus Budget Reconciliation Act of 1981 (OBRA) was passed, giving priority to the lowest-income families to public housing while cutting federal funding to public housing overall (U.S. Senate Special Committee on Aging 1981, 19).",
        "Also considering the removal of racial segregation from Techwood Homes in the 1960s due to civil rights movements, it would seem as though the initial purpose of Techwood had been restored (Atlanta Housing). But that does not necessarily show the full picture. Funding cuts and revenue limits had essentially removed the incentive to keep Techwood Homes well maintained, so by the late 1980s it fell into complete despair (Atlanta History Center). Poverty, crime rates, and drugs completely filled the area, which was not the best look as the 1996 Atlanta Olympics were just around the corner&hellip;",
    ],
    ("25%", "of a tenant&rsquo;s income: the cap on public housing rent set by the 1969 Brooke Amendment.", "(Shared Humanity Project)"),
    "e2-peterson.jpg",
    "Photograph by David Tulis, <em>Atlanta Journal-Constitution</em>, 15 November 1993. Atlanta Journal-Constitution Photographs, Georgia State University Library (<a href=\"https://digitalcollections.library.gsu.edu/digital/collection/PlanATL/id/4406\">original record</a>).",
    "A young woman, Techwood tenant Sylvia Peterson, looks up in a hallway with boarded-up doors, graffiti on the walls and trash on the floor",
    ["Sylvia Peterson, one of the tenants of Techwood Homes, stands outside her apartment looking at the graffiti sprayed all over the walls. In the corner of the hallway lies accumulating trash and debris, behind which is a closed-off door from a tenant who had moved out of the property."],
    ["Sylvia was one of the 10 women who sued the Atlanta Housing Authority (responsible for Techwood Homes) due to the conditions of the place, where a court eventually mandated that they be moved to another apartment."],
    "If Techwood was a problem, what did fixing it mean?",
    ("exhibit-3.html", "Exhibit 3: The Olympics"),
    [
        '<a href="https://www.washingtonpost.com/archive/politics/1991/07/07/neighboring-housing-project-tarnishes-atlantas-dream-site-for-olympic-gold/46b177e2-6544-41d7-95c8-bacabc775aa1/">Parker, The Washington Post, 1991</a>',
        '<a href="https://library.cqpress.com/cqalmanac/document.php?id=cqal49-1399761">CQ Almanac 1949, Congressional Quarterly</a>',
        '<a href="https://www.presidency.ucsb.edu/documents/letter-the-speaker-the-housing-bill">Truman, &ldquo;Letter to the Speaker on the Housing Bill,&rdquo; 1949</a>',
        '<a href="https://sharedhumanityproject.org/1979-1964/1969-brooke-amendment">Shared Humanity Project, &ldquo;1969 Brooke Amendment&rdquo;</a>',
        '<a href="https://www.aging.senate.gov/imo/media/doc/reports/rpt681.pdf">U.S. Senate Special Committee on Aging, 1981</a>',
        '<a href="https://www.atlantahousing.org/about-us/ah-history/">Atlanta Housing, &ldquo;AH History&rdquo;</a>',
        '<a href="https://www.atlantahistorycenter.com/programs-events/public-programs/olympic-paralympic-games-celebration/sites-and-venues-of-96/site-of-techwood-and-clark-howell-homes/">Atlanta History Center, &ldquo;Site of Techwood and Clark Howell Homes&rdquo;</a>',
    ],
)

# ---------- Exhibit 3 ----------
e3 = exhibit(
    3, "1990 to 1996", "The Olympics and Demolition",
    "&ldquo;Part of creating a new place is that we wanted to put some distance between the old bad history and the new history.&rdquo;",
    "Renee Glover, director of the Atlanta Housing Authority during the 1996 Olympics (Stokes)",
    [
        "Techwood Homes, the public housing next to Georgia Tech, had stood since 1936. Then, in 1990, Atlanta won the 1996 Olympic Games. City leaders worried about what international guests and athletes &ldquo;would think about the high crime and poverty at Techwood Homes&rdquo; (Holliman). Fixing Techwood became a question of how Atlanta would look to the world.",
        "The answer was demolition. Techwood and the neighboring Clark Howell Homes became part of the city&rsquo;s &ldquo;Olympic Legacy Program&rdquo; (GAO 34). On 12 May 1995, the Atlanta Housing Authority began tearing the buildings down &ldquo;amid protest from former residents&rdquo; (Gustafson 199). The GAO reports that &ldquo;nearly all of the over 1,000 original units were demolished&rdquo; (8). The first plan for the new mixed-income community, Centennial Place, called for &ldquo;replacing only one in three public housing units&rdquo; (GAO 16).",
        "Seth Gustafson, a University of Georgia geographer, writes that &ldquo;thousands&rdquo; of residents were displaced when Techwood, Clark Howell, and East Lake Meadows were torn down &ldquo;in preparation for the Olympics&rdquo; (207). Many had deep roots: the average Techwood resident had lived there &ldquo;nearly eight years&rdquo; (207). Two-thirds of former Techwood residents took Section 8 certificates to rent elsewhere (GAO 35). &ldquo;We was family,&rdquo; said Margie Smith, who moved to Techwood in 1976. &ldquo;Even though we were public housing, we were a neighborhood&rdquo; (Stokes).",
    ],
    ("1 in 3", "public housing units would be replaced, under the first plan for Centennial Place.", "(GAO 16)"),
    "e3-gao-timeline.png",
    "Figure I.1, &ldquo;Time Line for Centennial Place,&rdquo; U.S. General Accounting Office, 1998, p. 34.",
    "A 1998 government timeline bar from 1993 to 2002, with twelve small labeled dots marking steps such as Relocation started in April 1995 and Phase I demolition started in May 1995.",
    ["This 1998 government timeline tells the redevelopment as a straight line of progress. Twelve dated steps run from &ldquo;Implementation grant awarded&rdquo; in 1993 to the last phase expected in 2002. Every step gets the same small dot and the same short label."],
    ["&ldquo;Relocation started,&rdquo; in April 1995, looks no different from &ldquo;Program manager procured.&rdquo; One month later, demolition begins. The chart never says how many families moved, or where they went. On this line, where are the people?"],
    "Who came back?",
    ("exhibit-4.html", "Exhibit 4: Today"),
    [
        'Gustafson, Seth. &ldquo;Displacement and the Racial State in Olympic Atlanta, 1990-1996.&rdquo; <em>Southeastern Geographer</em>, 2013.',
        'Holliman, Irene V. &ldquo;Techwood Homes.&rdquo; <em>New Georgia Encyclopedia</em>, 2008.',
        'Stokes, Stephannie. &ldquo;The &rsquo;96 Olympics: Techwood and the New Face of Public Housing.&rdquo; <a href="https://www.wabe.org/96-olympics-techwood-and-new-face-public-housing/">WABE, 2016</a> (radio story with audio).',
        'U.S. General Accounting Office. <a href="https://www.gao.gov/assets/rced-98-187.pdf"><em>HOPE VI: Progress and Problems in Revitalizing Distressed Public Housing</em></a>, 1998.',
    ],
)

# ---------- Exhibit 4 (placeholder until Judson's text is in) ----------
e4 = exhibit(
    4, "1996 to today", "Centennial Place Today",
    "Opening quote to add.",
    "Speaker and source to add",
    ["Exhibit 4 text goes here: about three short paragraphs on Centennial Place today, who lives there, and how much of it is affordable, with in-text citations."],
    ("TBD", "Key number to add (for example, the share of Centennial Place units kept for public housing).", "(Source)"),
    None,
    "Photo credit to add. If it is our own photo, label it &ldquo;Photograph by [name], 2026.&rdquo;",
    "A present-day photo of Centennial Place",
    ["What the image wants viewers to see, about 50 words."],
    ["Who or what is missing from the image, about 50 words, backed by a fact."],
    "Next time you walk past Centennial Place, ask who is missing from the picture.",
    ("works-cited.html", "Works Cited"),
    ["Sources to add."],
    note="Placeholder: this page is waiting for the Exhibit 4 text from the Google Doc.",
)

# ---------- Home ----------
home_body = f"""    <div class="page">
      <section class="hero">
        <h1>{TITLE}</h1>
        <p class="thesis">The land beside Georgia Tech was cleared of its residents in the 1930s, and again before the 1996 Olympics. Both times, the official pictures called it progress. This exhibition looks at what those pictures left out.</p>
        <div class="hero-frame">
          <div class="crop placard">
            <blockquote>
              <p>&ldquo;Techwood Homes is more than decent housing in beautiful surroundings made available to persons who have never known of their own experience of what a home could be.&rdquo;</p>
              <cite>Horatio Hackett, Public Works Administration, at the dedication of Techwood Homes, 1936</cite>
            </blockquote>
          </div>
          <aside class="outside" aria-label="Outside the frame">
            <strong>Outside the frame</strong>
            <span class="big">1,611</span>
            families were pushed out of Tanyard Bottom to build it. 604 white families moved in.
            <span class="cite">(Holliman)</span>
          </aside>
        </div>
      </section>
    </div>

    <section class="band" aria-labelledby="intro">
      <div class="page">
        <div class="measure">
          <h2 id="intro">Introduction</h2>
          <p>Located just south of the Georgia Tech campus in Atlanta, Georgia, Techwood Homes was the first government-funded housing project in the US<sup><a href="#n1">1</a></sup>. Its dedication in the year 1935 was met with widespread celebration across the country, with 50,000 people gathering at Grant Field just to witness its opening<sup><a href="#n2">2</a></sup>. More importantly, it stood as a strong symbol of the &ldquo;American Dream&rdquo; and the many prosperous years of development that would be sure to follow it.</p>
          <p>Or so people thought. A mere 60 years later, Techwood Homes would find itself destroyed to rubble. Many blamed increasing crime rates and impoverished conditions for its downfall. But does that really show the full picture?</p>
          <p>The goal of this exhibition is to bring to light the tragic story of Techwood Homes, from the controversial clearing of what lay before it to its demolition and what remains today. But more importantly, it is to also highlight how, as in countless other examples in the city&rsquo;s history, Atlanta&rsquo;s economic development has repeatedly come at a social cost. Thus, by exploring the sense of sight through this exhibition, we show how the focus on economic growth and expansion can often compromise the stability of many if left neglected, even if it may not seem so upon initial glance.</p>
          <ol class="notes">
            <li id="n1"><a href="https://sites.gsu.edu/historyofourstreets/2022/04/11/techwood-homes/">&ldquo;Techwood Homes,&rdquo; History of Our Streets, Georgia State University, 2022</a></li>
            <li id="n2"><a href="https://www.readamericanhistory.com/p/the-story-of-techwood-homes">&ldquo;The Story of Techwood Homes,&rdquo; Read American History</a></li>
          </ol>
        </div>
      </div>
    </section>

    <section class="band" aria-labelledby="tl">
      <div class="page">
        <h2 id="tl">One piece of land</h2>
        <ol class="timeline">
          <li><span class="year">Before 1934</span><span class="event">Tanyard Bottom</span><p>A poor neighborhood of Black and white families.</p></li>
          <li class="cleared"><span class="year">1934 to 1936</span><a class="event" href="exhibit-1.html">Techwood Homes is built</a><p>About 1,600 families pushed out; 604 white families move in.</p></li>
          <li><span class="year">1960s to 1980s</span><a class="event" href="exhibit-2.html">The decline</a><p>Policy changes and funding cuts; Techwood is seen as a &ldquo;problem.&rdquo;</p></li>
          <li class="cleared"><span class="year">1995 to 1996</span><a class="event" href="exhibit-3.html">The Olympics</a><p>Techwood is demolished before the Games.</p></li>
          <li><span class="year">Today</span><a class="event" href="exhibit-4.html">Centennial Place</a><p>A mixed-income neighborhood on the same land.</p></li>
        </ol>
        <p class="timeline-key">The <span>red</span> points mark the two times the land was cleared.</p>
      </div>
    </section>

    <section class="band" aria-labelledby="ex">
      <div class="page">
        <h2 id="ex">The four exhibits</h2>
        <ol class="index">
          <li><a href="exhibit-1.html"><span class="n">1</span><span><span class="t">The Promise</span><span class="era">1930s</span></span><span class="q">What were people shown?</span></a></li>
          <li><a href="exhibit-2.html"><span class="n">2</span><span><span class="t">The Decline</span><span class="era">1960s to 1980s</span></span><span class="q">Who described Techwood, and how?</span></a></li>
          <li><a href="exhibit-3.html"><span class="n">3</span><span><span class="t">The Olympics and Demolition</span><span class="era">1990 to 1996</span></span><span class="q">Whose progress?</span></a></li>
          <li><a href="exhibit-4.html"><span class="n">4</span><span><span class="t">Centennial Place Today</span><span class="era">1996 to today</span></span><span class="q">What has been gained, lost, or made less visible?</span></a></li>
        </ol>
      </div>
    </section>"""

home = page("index.html", f"{TITLE} | Techwood Homes Digital Exhibition", home_body,
            "A digital exhibition on Techwood Homes, Atlanta, seen through the lens of sight.")

# ---------- Works Cited ----------
outside = [
    'Atlanta History Center. &ldquo;Site of Techwood and Clark Howell Homes.&rdquo; <em>Atlanta History Center</em>, <a href="https://www.atlantahistorycenter.com/programs-events/public-programs/olympic-paralympic-games-celebration/sites-and-venues-of-96/site-of-techwood-and-clark-howell-homes/">www.atlantahistorycenter.com/programs-events/public-programs/olympic-paralympic-games-celebration/sites-and-venues-of-96/site-of-techwood-and-clark-howell-homes/</a>.',
    'Atlanta Housing. &ldquo;AH History.&rdquo; <em>Atlanta Housing</em>, <a href="https://www.atlantahousing.org/about-us/ah-history/">www.atlantahousing.org/about-us/ah-history/</a>.',
    'Atlanta Housing Interplay. &ldquo;Techwood Before and After.&rdquo; <a href="https://www.atlhousing.org/techwood-before-after">www.atlhousing.org/techwood-before-after</a>.',
    'Congressional Quarterly. &ldquo;Housing Act of 1949.&rdquo; <em>CQ Almanac 1949</em>, <a href="https://library.cqpress.com/cqalmanac/document.php?id=cqal49-1399761">library.cqpress.com/cqalmanac/document.php?id=cqal49-1399761</a>.',
    'Gustafson, Seth. &ldquo;Displacement and the Racial State in Olympic Atlanta, 1990-1996.&rdquo; <em>Southeastern Geographer</em>, vol. 53, no. 2, 2013, pp. 198-213, <a href="https://doi.org/10.1353/sgo.2013.0016">https://doi.org/10.1353/sgo.2013.0016</a>.',
    'Hackett, Horatio B. &ldquo;Address Delivered by Colonel Horatio B. Hackett, Assistant Administrator, Public Works Administration, at the Dedication for the PWA&rsquo;s Techwood Homes Slum Clearance.&rdquo; PWA Press Section, Federal Emergency Administration of Public Works, no. 2062, 1936, pp. 553-564.',
    'Holliman, Irene V. &ldquo;Techwood Homes.&rdquo; <em>New Georgia Encyclopedia</em>, 20 June 2008, <a href="https://www.georgiaencyclopedia.org/articles/arts-culture/techwood-homes/">www.georgiaencyclopedia.org/articles/arts-culture/techwood-homes/</a>.',
    'Parker. &ldquo;Neighboring Housing Project Tarnishes Atlanta&rsquo;s Dream Site for Olympic Gold.&rdquo; <em>The Washington Post</em>, 7 July 1991, <a href="https://www.washingtonpost.com/archive/politics/1991/07/07/neighboring-housing-project-tarnishes-atlantas-dream-site-for-olympic-gold/46b177e2-6544-41d7-95c8-bacabc775aa1/">www.washingtonpost.com/archive/politics/1991/07/07/neighboring-housing-project-tarnishes-atlantas-dream-site-for-olympic-gold/</a>.',
    '&ldquo;The Story of Techwood Homes.&rdquo; <em>Read American History</em>, <a href="https://www.readamericanhistory.com/p/the-story-of-techwood-homes">www.readamericanhistory.com/p/the-story-of-techwood-homes</a>.',
    'Shared Humanity Project. &ldquo;1969 Brooke Amendment.&rdquo; <a href="https://sharedhumanityproject.org/1979-1964/1969-brooke-amendment">sharedhumanityproject.org/1979-1964/1969-brooke-amendment</a>.',
    'Stokes, Stephannie. &ldquo;The &rsquo;96 Olympics: Techwood and the New Face of Public Housing.&rdquo; <em>WABE</em>, 2016, <a href="https://www.wabe.org/96-olympics-techwood-and-new-face-public-housing/">www.wabe.org/96-olympics-techwood-and-new-face-public-housing/</a>.',
    '&ldquo;Techwood Homes.&rdquo; <em>History of Our Streets</em>, Georgia State University, 11 Apr. 2022, <a href="https://sites.gsu.edu/historyofourstreets/2022/04/11/techwood-homes/">sites.gsu.edu/historyofourstreets/2022/04/11/techwood-homes/</a>.',
    'Truman, Harry S. &ldquo;Letter to the Speaker on the Housing Bill.&rdquo; 1949. <em>The American Presidency Project</em>, <a href="https://www.presidency.ucsb.edu/documents/letter-the-speaker-the-housing-bill">www.presidency.ucsb.edu/documents/letter-the-speaker-the-housing-bill</a>.',
    'United States, General Accounting Office. <em>HOPE VI: Progress and Problems in Revitalizing Distressed Public Housing</em>. GAO/RCED-98-187, July 1998, <a href="https://www.gao.gov/assets/rced-98-187.pdf">www.gao.gov/assets/rced-98-187.pdf</a>.',
    'United States, Senate, Special Committee on Aging. Report, 1981, <a href="https://www.aging.senate.gov/imo/media/doc/reports/rpt681.pdf">www.aging.senate.gov/imo/media/doc/reports/rpt681.pdf</a>.',
]
media = [
    'Charles F. Palmer, photograph of a Techwood Homes kitchen, 1930s. Federal Administration Section for Public Works. (Exhibit 1)',
    'Tulis, David. &ldquo;Atlanta Housing Authority Project, Techwood Homes Apartments, November 15, 1993.&rdquo; <em>Atlanta Journal-Constitution</em>, 1993. Planning Atlanta collection, Georgia State University Library, <a href="https://digitalcollections.library.gsu.edu/digital/collection/PlanATL/id/4406">digitalcollections.library.gsu.edu/digital/collection/PlanATL/id/4406</a>. (Exhibit 2)',
    'U.S. General Accounting Office, Figure I.1, &ldquo;Time Line for Centennial Place,&rdquo; 1998, p. 34. (Exhibit 3)',
]
def lis(xs): return "\n".join(f"          <li>{x}</li>" for x in xs)
wc_body = f"""    <div class="page">
      <section class="opener">
        <h1>Works Cited</h1>
        <p class="where" style="margin-top:20px">Every source quoted or used in the exhibits, in MLA style. Our own media comes first, separate from outside sources.</p>
      </section>

      <section class="cited-group" aria-labelledby="own">
        <h2 id="own">Our own media</h2>
        <p class="todo">To add: photos the team takes at Centennial Place, credited as &ldquo;Photograph by [name], 2026.&rdquo;</p>
      </section>

      <section class="cited-group" aria-labelledby="imgs">
        <h2 id="imgs">Images from outside sources</h2>
        <ul class="cited">
{lis(media)}
        </ul>
      </section>

      <section class="cited-group" aria-labelledby="out">
        <h2 id="out">Outside sources</h2>
        <ul class="cited">
{lis(outside)}
        </ul>
      </section>
    </div>"""
wc = page("works-cited.html", f"Works Cited | {TITLE}", wc_body, f"Works cited for {TITLE}.")

for name, content in [("index.html", home), ("exhibit-1.html", e1), ("exhibit-2.html", e2),
                      ("exhibit-3.html", e3), ("exhibit-4.html", e4), ("works-cited.html", wc)]:
    with open(os.path.join(OUT, name), "w") as f:
        f.write(content)
print("ok")
