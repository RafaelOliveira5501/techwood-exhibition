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
  <script src="viewer.js" defer></script>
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
    pair = isinstance(image, list)
    if pair:
        figs = "\n".join(
            f'''        <figure>
          <p class="pair-label">{im["label"]}</p>
          <div class="crop"><a href="images/{im["file"]}" title="Open the full-size image"><img src="images/{im["file"]}" alt="{html.escape(im["alt"])}"></a></div>
          <figcaption>{im["credit"]}</figcaption>
        </figure>''' for im in image)
        artifact_html = f'''<div class="pair">
{figs}
        </div>
        <p class="pair-note">Select either photo to see it full size.</p>'''
    elif image:
        img = (f'<a href="images/{image}" title="Open the full-size image">'
               f'<img src="images/{image}" alt="{html.escape(alt)}"></a>')
        credit = credit + " Select the image to see it full size."
    else:
        img = f'<div class="missing" role="img" aria-label="{html.escape(alt)}">Image still to add: {html.escape(alt)}</div>'
    if not pair:
        artifact_html = f'''<figure>
          <div class="crop{" narrow" if image and image.endswith(".jpg") else ""}">{img}</div>
          <figcaption>{credit}</figcaption>
        </figure>'''
    portrait = (not pair) and bool(image) and image.endswith(".jpg")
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

      <div class="reading{" portrait" if portrait else ""}">
      <section class="artifact" aria-label="The artifact">
        {artifact_html}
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
    "“Techwood Homes is more than decent housing in beautiful surroundings made available to persons who have never known of their own experience what a home could be.”",
    "Horatio Hackett, PWA housing division director, 1936 (qtd. in Goldberg)",
    [
        "Long before techwood homes, an impoverished neighbourhood existed in its place known as Tanyard Bottom. Also known as Techwood flats, it was a slum community for low-income white and African American families – consisting mainly of wooden shacks that lacked basic utilities such as electricity or plumbing. Existing for over 50 years, these slums would be destroyed in favour of building a new and renovated housing project, which would then be called Techwood Homes.",
        "However, despite claiming that the project was intended to improve the living conditions of the “families who have never had real homes” (qtd. in Goldberg), evidence suggests that these impoverished people were displaced in favour of already working-class citizens due to strict income screening requirements. Additionally, only white families were allowed to live in Techwood homes, despite the slums originally consisting of almost 30% African Americans. Furthermore, although more than 1,600 families were displaced from the slums, only 604 other families were reintegrated into the project (Holliman).",
        "Many aspects are believed to be the actual motives behind the building of techwood homes. One of them was that nearby developers wished to clear the area of poverty and slum-like appearances, believing it would raise the price of commercial property they owned nearby (Holliman). Racial segregation was another important factor; whereby clearing the slums, they would be able to properly segregate African American families from the whites (Goldberg). Moreover, many believed the conditions of Tanyard Bottom invited mass crime and disease (Holliman). Thus, through its demolition, they would be able to “force” such conditions to the outskirts of the city.",
    ],
    ("604", "white families moved into Techwood Homes, after 1,611 families were pushed out of Tanyard Bottom.", "(Holliman)"),
    "e1-kitchen.png",
    "Promotional photograph of a Techwood Homes kitchen, 1930s, circulated by Charles F. Palmer and the Atlanta Housing Authority. Charles F. Palmer Papers, box 167, folder 8, Stuart A. Rose Manuscript, Archives, and Rare Book Library, Emory University (Goldberg, fig. 4).",
    "A 1936 promotional photograph of a Techwood Homes kitchen: a woman in a light dress reaches into an open upper cabinet, next to a small electric stove, a wide white sink and a rounded refrigerator. A typed label on the print reads Techwood Project, Atlanta Georgia, Typical Kitchen.",
    ["This photograph was showcased in promotional material such as magazines throughout the city to promote Techwood Homes (Goldberg). The image focuses on the concept of the eat-in kitchen as a sign of modernism and hygiene. But more importantly, it aimed to highlight the \"newly found\" economic prosperity granted to those who previously lived in the slums."],
    ["In reality, however, many believe this was a cover-up for all the impoverished families who were displaced as a result of the project.", "Some believe he pushed for its demolition to increase the prices of his real estates nearby (Holliman)."],
    "If this was the promise, what happened next?",
    ("exhibit-2.html", "Exhibit 2: The Decline"),
    [
        'Goldberg, J. Nathan. <a href="https://www.atlhousing.org/techwood-before-after">&ldquo;Techwood Before/After: Eat-In Kitchens and the Production of a New Deal Citizenry&rdquo;</a>. <em>Atlanta Housing Interplay</em>, 2022.',
        'Holliman, Irene V. <a href="https://www.georgiaencyclopedia.org/articles/arts-culture/techwood-homes/">&ldquo;Techwood Homes&rdquo;</a>. <em>New Georgia Encyclopedia</em>, 2008.',
        'Promotional photograph of a Techwood Homes kitchen. Charles F. Palmer Papers, Emory University (as Goldberg, fig. 4).',
        'Hackett, Horatio B. &ldquo;Address Delivered by Colonel Horatio B. Hackett, Assistant Administrator, Public Works Administration, at the Dedication for the PWA&rsquo;s Techwood Homes Slum Clearance.&rdquo; PWA Press Section, 1936.',
        '&ldquo;AH History.&rdquo; <a href="https://www.atlantahousing.org/about-us/ah-history/"><em>Atlanta Housing</em></a>.',
        'Rogers, Katelynn. <a href="https://sites.gsu.edu/historyofourstreets/2022/04/11/techwood-homes/">&ldquo;Techwood Homes&rdquo;</a>. <em>The Histories of Our Streets</em>, 2022.',
    ],
)

# ---------- Exhibit 2 ----------
e2 = exhibit(
    2, "1960s to 1980s", "The Decline",
    "“a dangerous, rundown public-housing project infested with crack dealers, afflicted with bad plumbing and home to 1,200 residents trapped in poverty.”",
    "Laura Parker, <em>The Washington Post</em>, 1991 (Parker)",
    [
        "Despite the initial controversy associated with Techwood Homes, for years it stood as a strong symbol of stability for mid-income families. However, a series of federal decisions would change the fate of the area, but not in the way many expected. In the year 1949, U.S. Congress passed the Housing Act, which enforced a maximum income limit for those living in government housing. In other words, all those whose salaries exceeded the limit were evicted from Techwood Homes, resulting in lower-class tenants taking their place (“Housing Act of 1949”). This came after immense pressure from real estate brokers to prevent public housing from serving working and middle-class families (Truman).",
        "Furthermore, the Brooke Amendment was passed in the year 1969, which placed a cap on the rent of public housing equal to 25% of a tenant’s income (“1969 Brooke Amendment”). As a result, this resulted in a heavier burden to maintain public housing projects such as Techwood Homes. Finally, the Omnibus Budget Reconciliation Act of 1981 (OBRA) was passed, giving priority to the lowest-income families to public housing while cutting federal funding to public housing overall (United States, Congress, Senate, Special Committee on Aging 19).",
        "Also considering the removal of racial segregation from Techwood Homes in the 1960s due to civil rights movements, it would seem as though the initial purpose of Techwood had been restored (“AH History”). But that does not necessarily show the full picture. Funding cuts and revenue limits had essentially removed the incentive to keep Techwood Homes well maintained, so by the late 1980s it fell into complete despair (“Site of Techwood”). Poverty, crime rates, and drugs completely filled the area, which was not the best look as the 1996 Atlanta Olympics were just around the corner…",
    ],
    ("25%", "of a tenant&rsquo;s income: the cap on public housing rent set by the 1969 Brooke Amendment.", "(&ldquo;1969 Brooke Amendment&rdquo;)"),
    "e2-peterson.jpg",
    "Photograph by David Tulis, <em>Atlanta Journal-Constitution</em>, 15 November 1993. <em>Planning Atlanta: A New City in the Making, 1930s-1990s</em>, Georgia State University Library (<a href=\"https://digitalcollections.library.gsu.edu/digital/collection/PlanATL/id/4406\">original record</a>).",
    "A 1993 color photograph of Techwood tenant Sylvia Peterson, a young Black woman in a blue T-shirt and jeans, leaning in a doorway and looking up. Plywood boards cover the doors behind her, one sprayed with graffiti, and trash lies on the hallway floor.",
    ["Sylvia Peterson, one of the tenants of Techwood Homes, stands outside her apartment looking at the graffiti sprayed all over the walls. In the corner of the hallway lies accumulating trash and debris, behind which is a closed-off door from a tenant who had moved out of the property."],
    ["Sylvia was one of the 10 women who sued the Atlanta Housing Authority (responsible for Techwood Homes) due to the conditions of the place, where a court eventually mandated that they be moved to another apartment (Tulis)."],
    "If Techwood was a problem, what did fixing it mean?",
    ("exhibit-3.html", "Exhibit 3: The Olympics"),
    [
        '&ldquo;AH History.&rdquo; <a href="https://www.atlantahousing.org/about-us/ah-history/"><em>Atlanta Housing</em></a>.',
        '&ldquo;Housing Act of 1949.&rdquo; <a href="https://library.cqpress.com/cqalmanac/document.php?id=cqal49-1399761"><em>CQ Almanac 1949</em></a>, Congressional Quarterly.',
        '&ldquo;1969 Brooke Amendment.&rdquo; <a href="https://sharedhumanityproject.org/1979-1964/1969-brooke-amendment"><em>The Shared Humanity Project</em></a>.',
        'Parker, Laura. <a href="https://www.washingtonpost.com/archive/politics/1991/07/07/neighboring-housing-project-tarnishes-atlantas-dream-site-for-olympic-gold/46b177e2-6544-41d7-95c8-bacabc775aa1/">&ldquo;Neighboring Housing Project Tarnishes Atlanta&rsquo;s Dream Site for Olympic Gold&rdquo;</a>. <em>The Washington Post</em>, 1991.',
        '&ldquo;Site of Techwood and Clark Howell Homes.&rdquo; <a href="https://www.atlantahistorycenter.com/programs-events/public-programs/olympic-paralympic-games-celebration/sites-and-venues-of-96/site-of-techwood-and-clark-howell-homes/"><em>Atlanta History Center</em></a>.',
        'Truman, Harry S. <a href="https://www.presidency.ucsb.edu/documents/letter-the-speaker-the-housing-bill">&ldquo;Letter to the Speaker on the Housing Bill&rdquo;</a>. 1949.',
        'Tulis, David. <a href="https://digitalcollections.library.gsu.edu/digital/collection/PlanATL/id/4406">&ldquo;Atlanta Housing Authority Project, Techwood Homes Apartments, November 15, 1993&rdquo;</a>. Georgia State University Library.',
        'United States, Congress, Senate, Special Committee on Aging. <a href="https://www.aging.senate.gov/imo/media/doc/reports/rpt681.pdf"><em>Omnibus Budget Reconciliation Act of 1981</em></a>. 1981.',
    ],
)

# ---------- Exhibit 3 ----------
e3 = exhibit(
    3, "1990 to 1996", "The Olympics and Demolition",
    "&ldquo;Part of creating a new place is that we wanted to put some distance between the old bad history and the new history.&rdquo;",
    "Renee Glover, director of the Atlanta Housing Authority during the 1996 Olympics (Stokes)",
    [
        "Techwood Homes, the public housing next to Georgia Tech, had stood since 1936. Then, in 1990, Atlanta won the 1996 Olympic Games. City leaders worried about what international guests and athletes &ldquo;would think about the high crime and poverty at Techwood Homes&rdquo; (Holliman). Fixing Techwood became a question of how Atlanta would look to the world.",
        "The answer was demolition. Techwood and the neighboring Clark Howell Homes became part of the city&rsquo;s &ldquo;Olympic Legacy Program,&rdquo; according to a 1998 report by the United States General Accounting Office (34). On 12 May 1995, the Atlanta Housing Authority began tearing the buildings down &ldquo;amid protest from former residents&rdquo; (Gustafson 199). The same government report says that &ldquo;nearly all of the over 1,000 original units were demolished&rdquo; (United States, General Accounting Office 8). The first plan for the new mixed-income community, Centennial Place, called for &ldquo;replacing only one in three public housing units&rdquo; (United States, General Accounting Office 16).",
        "Seth Gustafson, a University of Georgia geographer, writes that &ldquo;thousands&rdquo; of residents were displaced when Techwood, Clark Howell, and East Lake Meadows were torn down &ldquo;in preparation for the Olympics&rdquo; (207). Many had deep roots: the average Techwood resident had lived there &ldquo;nearly eight years&rdquo; (207). Two-thirds of former Techwood residents took Section 8 certificates to rent elsewhere (United States, General Accounting Office 35). &ldquo;We was family,&rdquo; said Margie Smith, who moved to Techwood in 1976. &ldquo;Even though we were public housing, we were a neighborhood&rdquo; (Stokes).",
    ],
    ("1 in 3", "public housing units would be replaced, under the first plan for Centennial Place.", "(United States, General Accounting Office 16)"),
    "e3-gao-timeline.png",
    "Fig. 1. &ldquo;Time Line for Centennial Place&rdquo; (figure I.1), from United States, General Accounting Office, <em>HOPE VI: Progress and Problems in Revitalizing Distressed Public Housing</em>, 1998, p. 34.",
    "A 1998 government timeline bar from 1993 to 2002, with twelve small labeled dots marking steps such as Relocation started in April 1995 and Phase I demolition started in May 1995.",
    ["This 1998 government timeline tells the redevelopment as a straight line of progress. Twelve dated steps run from &ldquo;Implementation grant awarded&rdquo; in 1993 to the last phase expected in 2002. Every step gets the same small dot and the same short label."],
    ["&ldquo;Relocation started,&rdquo; in April 1995, looks no different from &ldquo;Program manager procured.&rdquo; One month later, demolition begins. The chart never says how many families moved, or where they went. On this line, where are the people?"],
    "Who came back?",
    ("exhibit-4.html", "Exhibit 4: Today"),
    [
        'Gustafson, Seth. &ldquo;Displacement and the Racial State in Olympic Atlanta, 1990-1996.&rdquo; <em>Southeastern Geographer</em>, 2013.',
        'Holliman, Irene V. &ldquo;Techwood Homes.&rdquo; <em>New Georgia Encyclopedia</em>, 2008.',
        'Stokes, Stephannie. &ldquo;The &rsquo;96 Olympics: Techwood and the New Face of Public Housing.&rdquo; <a href="https://www.wabe.org/96-olympics-techwood-and-new-face-public-housing/"><em>WABE</em></a> (radio story with audio).',
        'United States, General Accounting Office. <a href="https://www.gao.gov/assets/rced-98-187.pdf"><em>HOPE VI: Progress and Problems in Revitalizing Distressed Public Housing</em></a>, 1998.',
    ],
)

# ---------- Exhibit 4 (Judson) ----------
e4 = exhibit(
    4, "1996 to today", "Centennial Place Today",
    "&ldquo;[O]nly seventy-eight of the original Techwood Homes residents returned to live at the newly renovated site, which was renamed Centennial Place.&rdquo;",
    "Irene V. Holliman, <em>New Georgia Encyclopedia</em> (Holliman)",
    [
        "By 1990, “the conditions of Techwood had become miserable” (Rogers). It was only a matter of time before it was demolished. In 1990, it was announced the city of Atlanta would host the 1996 Olympics. The city of Atlanta was worried about what athletes and visitors “would think about the high crime and poverty at Techwood Homes” (Holliman). This led to the decision to demolish the techwoods home buildings.",
        "Where the older buildings were is now the Centennial place. The Centennial place is a mixed-income housing complex which is different from the older buildings which were more lower-income housing.",
        "Building newer and more modern buildings to replace older outdated buildings is not a bad thing. However, a lot of the residents of the original techwoods homes building got displaced and did not return to the new building. The Centennial Place was built to paint a picture of Atlanta as being nice to live in but it came at the cost of people losing their homes by building the centennial place to be more mixed income focus rather than lower income focused.",
    ],
    ("&lt;40%", "Less than 40% of Centennial Place&rsquo;s units were reserved for affordable housing.", "(Rogers)"),
    [
        {"file": "e4-before.jpg", "label": "Before: Techwood Homes",
         "alt": "A black-and-white photograph of Techwood Homes Building No. 19 before it was torn down: a plain three-story red-brick apartment block with some windows boarded up, trees on a grassy slope, and two old cars parked on the street in front.",
         "credit": "Photo 1: 5. View east side (right) and south side (left), from southeast facing northwest, 189, 191 Merritts Avenue, 562 Techwood Drive. - Techwood Homes, Building No. 19, 562-568 Techwood Drive &amp; 189-191 Merritts Avenue, Atlanta, Fulton County, GA Photos from Survey HABS GA-2257-W. Photograph by Jennifer Almand, Library of Congress (<a href=\"https://www.loc.gov/item/ga0804/\">original record</a>)."},
        {"file": "e4-after.jpg", "label": "Today: Centennial Place",
         "alt": "A color photograph of Centennial Place today: a two-story red-brick building with white trim and a columned front porch, a brick sign that reads Centennial Place, flower beds, and two green and white flags under a clear blue sky.",
         "credit": "Photo Taken by Kevin Bradley, via Google Maps."},
    ],
    None,
    None,
    ["These photos show how this building has changed to look a lot nicer. The building was built to paint a picture to visitors of Atlanta during the Olympics that Atlanta is a modern city and is a very nice city to live in which is different from the poor and outdated look of the original techwood homes buildings."],
    ["What these images don’t show is that most of the people originally living in the original techwood homes buildings did not return to the new buildings that were built. Former residents “were supposed to be given vouchers,” but “the majority of residents did not actually receive these vouchers or were not allowed back at all.” This was because “Centennial Place only reserved less than 40% of its units for affordable housing” (Rogers). The photos don’t show what it cost to replace the techwoods homes buildings with the Centennial Place. Think about where you are living right now and ask this: what might it have cost to build where you are currently living?"],
    "What might it have cost to build where you are currently living?",
    ("works-cited.html", "Works Cited"),
    [
        'Almand, Jennifer. <a href="https://www.loc.gov/item/ga0804/">&ldquo;Techwood Homes, Building No. 19&rdquo;</a>. Historic American Buildings Survey, Library of Congress.',
        'Bradley, Kevin. Photograph of Centennial Place. <em>Google Maps</em>.',
        'Holliman, Irene V. <a href="https://www.georgiaencyclopedia.org/articles/arts-culture/techwood-homes/">&ldquo;Techwood Homes&rdquo;</a>. <em>New Georgia Encyclopedia</em>, 2008.',
        'Rogers, Katelynn. <a href="https://sites.gsu.edu/historyofourstreets/2022/04/11/techwood-homes/">&ldquo;Techwood Homes&rdquo;</a>. <em>The Histories of Our Streets</em>, 2022.',
    ],
)

# ---------- Home ----------
home_body = f"""    <div class="page">
      <section class="hero">
        <h1>{TITLE}</h1>
        <p class="thesis">The land beside Georgia Tech was cleared of its residents in the 1930s, and again before the 1996 Olympics. Both times, the official pictures called it progress. This exhibition looks at what those pictures left out.</p>
        <div class="hero-frame">
          <div class="crop placard">
            <blockquote>
              <p>&ldquo;Techwood Homes is more than decent housing in beautiful surroundings made available to persons who have never known of their own experience what a home could be.&rdquo;</p>
              <cite>Horatio B. Hackett, Public Works Administration, at a ceremony at Techwood, 1 September 1936 (qtd. in Goldberg)</cite>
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
          <p>Located just south of the Georgia Tech campus in Atlanta, Georgia, Techwood Homes was the first government-funded housing project in the US (Rogers). Its dedication in the year 1935 was met with widespread celebration across the country, with 50,000 people gathering at Grant Field just to witness its opening (Nolan). More importantly, it stood as a strong symbol of the &ldquo;American Dream&rdquo; and the many prosperous years of development that would be sure to follow it.</p>
          <p>Or so people thought. A mere 60 years later, Techwood Homes would find itself destroyed to rubble. Many blamed increasing crime rates and impoverished conditions for its downfall. But does that really show the full picture?</p>
          <p>The goal of this exhibition is to bring to light the tragic story of Techwood Homes, from the controversial clearing of what lay before it to its demolition and what remains today. But more importantly, it is to also highlight how, as in countless other examples in the city&rsquo;s history, Atlanta&rsquo;s economic development has repeatedly come at a social cost. Thus, by exploring the sense of sight through this exhibition, we show how the focus on economic growth and expansion can often compromise the stability of many if left neglected, even if it may not seem so upon initial glance.</p>
        </div>
      </div>
    </section>

    <section class="band" aria-labelledby="tl">
      <div class="page">
        <h2 id="tl">One piece of land</h2>
        <ol class="timeline">
          <li><span class="year">Before 1934</span><span class="event">Tanyard Bottom</span><p>A poor neighborhood of Black and white families.</p></li>
          <li class="cleared"><span class="year">1934 to 1936</span><a class="event" href="exhibit-1.html">Techwood Homes is built</a><p>1,611 families pushed out; 604 white families move in (Holliman).</p></li>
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
# ---------- Works Cited (one MLA list, sorted A to Z) ----------
def link(url):
    shown = url.replace("https://", "").replace("http://", "")
    return f'<a href="{url}">{shown}</a>'
ACC = "Accessed 29 Nov. 2026."
# (sort key, entry). MLA sorts by the first word, ignoring "The", and reads numbers as if spelled out.
cited = [
    ("ah history", f'&ldquo;AH History.&rdquo; <em>Atlanta Housing</em>, {link("https://www.atlantahousing.org/about-us/ah-history/")}. {ACC}'),
    ("almand", f'Almand, Jennifer, photographer. &ldquo;Techwood Homes, Building No. 19, 562-568 Techwood Drive &amp; 189-191 Merritts Avenue, Atlanta, Fulton County, GA.&rdquo; Historic American Buildings Survey, HABS GA-2257-W, photo 5. <em>Library of Congress</em>, {link("https://www.loc.gov/item/ga0804/")}.'),
    ("bradley", 'Bradley, Kevin. Photograph of Centennial Place. <em>Google Maps</em>. Accessed 30 Nov. 2026.'),
    ("goldberg", f'Goldberg, J. Nathan. &ldquo;Techwood Before/After: Eat-In Kitchens and the Production of a New Deal Citizenry.&rdquo; <em>Atlanta Housing Interplay</em>, edited by Christina E. Crawford, 15 July 2022, {link("https://www.atlhousing.org/techwood-before-after")}.'),
    ("gustafson", 'Gustafson, Seth. &ldquo;Displacement and the Racial State in Olympic Atlanta, 1990-1996.&rdquo; <em>Southeastern Geographer</em>, vol. 53, no. 2, 2013, pp. 198-213, <a href="https://doi.org/10.1353/sgo.2013.0016">https://doi.org/10.1353/sgo.2013.0016</a>.'),
    ("hackett", 'Hackett, Horatio B. &ldquo;Address Delivered by Colonel Horatio B. Hackett, Assistant Administrator, Public Works Administration, at the Dedication for the PWA&rsquo;s Techwood Homes Slum Clearance.&rdquo; PWA Press Section, Federal Emergency Administration of Public Works, no. 2062, 1936, pp. 553-564.'),
    ("help me code", '&ldquo;Help me code our Techwood Homes digital exhibition website from my design, and check its citations and quotes against the sources&rdquo; prompt. <em>Claude</em>, Opus 5.5 version, Anthropic, 30 Nov. 2026, <a href="https://claude.ai">claude.ai</a>.'),
    ("holliman", f'Holliman, Irene V. &ldquo;Techwood Homes.&rdquo; <em>New Georgia Encyclopedia</em>, 20 June 2008, {link("https://www.georgiaencyclopedia.org/articles/arts-culture/techwood-homes/")}.'),
    ("housing act of 1949", f'&ldquo;Housing Act of 1949.&rdquo; <em>CQ Almanac 1949</em>, 5th ed., Congressional Quarterly, 1950, {link("https://library.cqpress.com/cqalmanac/document.php?id=cqal49-1399761")}.'),
    ("nineteen sixty-nine brooke amendment", f'&ldquo;1969 Brooke Amendment.&rdquo; <em>The Shared Humanity Project</em>, {link("https://sharedhumanityproject.org/1979-1964/1969-brooke-amendment")}. {ACC}'),
    ("nolan", f'Nolan, Michael. &ldquo;The Story of Techwood Homes.&rdquo; <em>American History Was Never Black &amp; White</em>, 4 Nov. 2026, {link("https://www.readamericanhistory.com/p/the-story-of-techwood-homes")}.'),
    ("parker", f'Parker, Laura. &ldquo;Neighboring Housing Project Tarnishes Atlanta&rsquo;s Dream Site for Olympic Gold.&rdquo; <em>The Washington Post</em>, 7 July 1991, {link("https://www.washingtonpost.com/archive/politics/1991/07/07/neighboring-housing-project-tarnishes-atlantas-dream-site-for-olympic-gold/46b177e2-6544-41d7-95c8-bacabc775aa1/")}.'),
    ("promotional photograph", 'Promotional photograph of a Techwood Homes kitchen. 1930s. Charles F. Palmer Papers, box 167, folder 8, Stuart A. Rose Manuscript, Archives, and Rare Book Library, Emory University. Reproduced in Goldberg, fig. 4.'),
    ("rogers", f'Rogers, Katelynn. &ldquo;Techwood Homes.&rdquo; <em>The Histories of Our Streets</em>, Georgia State University, 11 Apr. 2022, {link("https://sites.gsu.edu/historyofourstreets/2022/04/11/techwood-homes/")}.'),
    ("site of techwood", f'&ldquo;Site of Techwood and Clark Howell Homes.&rdquo; <em>Atlanta History Center</em>, {link("https://www.atlantahistorycenter.com/programs-events/public-programs/olympic-paralympic-games-celebration/sites-and-venues-of-96/site-of-techwood-and-clark-howell-homes/")}. {ACC}'),
    ("stokes", f'Stokes, Stephannie. &ldquo;The &rsquo;96 Olympics: Techwood and the New Face of Public Housing.&rdquo; <em>WABE</em>, {link("https://www.wabe.org/96-olympics-techwood-and-new-face-public-housing/")}. {ACC}'),
    ("truman", f'Truman, Harry S. &ldquo;Letter to the Speaker on the Housing Bill.&rdquo; 17 June 1949. <em>The American Presidency Project</em>, edited by Gerhard Peters and John T. Woolley, {link("https://www.presidency.ucsb.edu/documents/letter-the-speaker-the-housing-bill")}.'),
    ("tulis", f'Tulis, David. &ldquo;Atlanta Housing Authority Project, Techwood Homes Apartments, November 15, 1993.&rdquo; 15 Nov. 1993. <em>Planning Atlanta: A New City in the Making, 1930s-1990s</em>, Atlanta Journal-Constitution Photographic Archive, Georgia State University Library, {link("https://digitalcollections.library.gsu.edu/digital/collection/PlanATL/id/4406")}.'),
    ("united states congress", f'United States, Congress, Senate, Special Committee on Aging. <em>Omnibus Budget Reconciliation Act of 1981, Public Law 97-35 (Selected Provisions Affecting the Elderly): An Information Paper</em>. 97th Congress, 1st session, committee print, Sept. 1981, {link("https://www.aging.senate.gov/imo/media/doc/reports/rpt681.pdf")}.'),
    ("united states general", f'United States, General Accounting Office. <em>HOPE VI: Progress and Problems in Revitalizing Distressed Public Housing</em>. GAO/RCED-98-187, July 1998, {link("https://www.gao.gov/assets/rced-98-187.pdf")}.'),
]
cited = [e for _, e in sorted(cited)]
def lis(xs): return "\n".join(f"          <li>{x}</li>" for x in xs)
wc_body = f"""    <div class="page">
      <section class="opener">
        <h1>Works Cited</h1>
        <p class="where" style="margin-top:20px">Every source quoted or used in the exhibits, in MLA style, in one list from A to Z.</p>
      </section>

      <section class="cited-group" aria-labelledby="all">
        <h2 id="all">Sources</h2>
        <ul class="cited">
{lis(cited)}
        </ul>
      </section>

      <section class="cited-group" aria-labelledby="ai">
        <h2 id="ai">Note on AI use</h2>
        <p class="ai-note">Rafael Oliveira planned and designed this website. He used Claude, an AI tool by Anthropic, to help write the website&rsquo;s code (HTML and CSS) and to check our citations and quotes against the sources. The exhibit texts were written by the group.</p>
      </section>
    </div>"""
wc = page("works-cited.html", f"Works Cited | {TITLE}", wc_body, f"Works cited for {TITLE}.")

for name, content in [("index.html", home), ("exhibit-1.html", e1), ("exhibit-2.html", e2),
                      ("exhibit-3.html", e3), ("exhibit-4.html", e4), ("works-cited.html", wc)]:
    with open(os.path.join(OUT, name), "w") as f:
        f.write(content)
print("ok")
