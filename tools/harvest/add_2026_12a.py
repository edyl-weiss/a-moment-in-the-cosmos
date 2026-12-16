"""December 2026: the Nancy Grace Roman Space Telescope's first images (released by NASA on 7 December 2026).
Run from the repo root:
    python3 tools/harvest/add_2026_12a.py
then tools/harvest/reschedule.py (which gives Roman's first images a head start, so they come up next).
Facts come from each NASA asset page (linked in `sources`); stories follow WRITING_GUIDE.md.

Six of the seven first images are here. Left out: the Beta Carinae coronagraph test, an animation of a star's
light being cancelled rather than a photograph, with no official image page.

Image files: NASA's asset server makes any size up to the release's base JPEG on request (the same
"dynamicimage" pattern as the other NASA photographs here). The base JPEG is the largest size offered short of
the gigapixel originals, so it is `origW` × `origH` and the full-resolution option in Immersive view; the display
copy is that scaled to 4,000 pixels on its long side. The mirror script downloads every file, so a wrong
guess shows up there as a failure.
"""
import json, os

ROOT = os.path.join(os.path.dirname(__file__), '..', '..')
COL = os.path.join(ROOT, 'src', 'data', 'collection')
ASSET = 'https://assets.science.nasa.gov/dynamicimage/assets/science/missions/rst/releases/2026/12/'
REC = {'kind': 'editorial', 'text': 'One of the Nancy Grace Roman Space Telescope’s first images, released by NASA on 7 December 2026 (an editorial selection, not an audience score).'}
WAVE = {'F062': '0.62 μm · Red light', 'F087': '0.87 μm · Near-infrared', 'F106': '1.06 μm · Near-infrared', 'F129': '1.29 μm · Near-infrared',
        'F146': '1.46 μm · Near-infrared (wide)', 'F158': '1.58 μm · Near-infrared', 'F184': '1.84 μm · Near-infrared', 'F213': '2.13 μm · Near-infrared'}
EYE = ('Most of this light is near-infrared, which the eye can’t see; only the bluest filter catches red light we could. '
       'The colors are assigned, from blue for the shortest wavelengths to red for the longest.')

def img(asset, w, h):
    k = 4000 / max(w, h)
    pw, ph = (round(w * k), round(h * k)) if k < 1 else (w, h)
    u = lambda a, b: f'{ASSET}{asset}?w={a}&h={b}&fit=clip'
    s = 1280 / max(w, h)
    out = {'pub': u(pw, ph), 'pubW': pw, 'pubH': ph, 'origW': w, 'origH': h, 'thumb': u(400, 400), 'screen': u(round(w * s), round(h * s))}
    if k < 1: out['large'] = u(w, h)
    return out

def ra_dec(ra, dec):
    h, m, s = (float(x) for x in ra.split(':'))
    sign = -1 if dec.startswith('-') else 1
    d, mi, se = (float(x) for x in dec.lstrip('-').split(':'))
    return round((h + m / 60 + s / 3600) * 15, 3), round(sign * (d + mi / 60 + se / 3600), 3)

def filters(colors):
    """colors: {'blue': ['F062', 'F087'], ...} in the release's order."""
    return [[f'{WAVE[f]} (Roman WFI {f})', c] for c, fs in colors.items() for f in fs]

def roman(slug, asset, w, h, cat, title, caption, celestial, credit, story, alt, explore, colors, summary, con, ra, dec,
          scale, observed, technique):
    page = f'https://science.nasa.gov/asset/roman/{slug}/'
    return {'id': f'nasa-roman-{slug}', 'cat': cat, 'org': 'nasa', 'tel': ['roman'], 'title': title, 'caption': caption,
            'releaseDate': '7 December 2026', 'celestial': celestial, 'img': img(asset, w, h), 'credit': credit, 'source': page,
            'recognition': REC, 'story': story, 'scale': scale,
            'understand': {'summary': summary, 'filters': filters(colors), 'eye': EYE},
            'behind': {'observatory': 'Nancy Grace Roman Space Telescope', 'instrument': 'Roman Wide Field Instrument (WFI)',
                       'people': f'See full credit: {credit}', 'exposure': observed, 'technique': technique,
                       'processing': 'Colors assigned by filter, as listed.'},
            'explore': explore,
            'sources': [[f'NASA image page ({title})', page],
                        ['NASA news release: first images from Roman', 'https://www.nasa.gov/news-release/nasa-releases-first-images-from-nancy-grace-roman-space-telescope/']],
            'alt': alt, 'sky': dict(zip(('con', 'ra', 'dec'), (con, *ra_dec(ra, dec))))}

CREDIT = lambda people, order='NASA, STScI, Caltech/IPAC': f'Image: {order}; Image Processing: {people}'
TEAM = 'Alyssa Pagan (STScI), Joseph DePasquale (STScI), Robert Hurt (Caltech/IPAC), Dario Fadda (STScI), Maxime Rizzo (NASA-GSFC)'

PHOTOS = [
  roman('carina-nebula-complex', 'STScI-01M9127D0NP9VQR3GVYXKY7AYM.jpg', 6000, 3731, 'nebula',
    'Roman’s first look at the Carina Nebula', 'Part of the Carina Nebula Complex, one of the first images from NASA’s Nancy Grace Roman Space Telescope',
    'Carina Nebula Complex, Gum 31, NGC 3324 · constellation Carina · about 7,600 light-years away (source figure)',
    CREDIT('Joseph DePasquale (STScI), Alyssa Pagan (STScI), Robert Hurt (Caltech/IPAC), Dario Fadda (STScI), Maxime Rizzo (NASA-GSFC)'),
    ['This is one of the first pictures from NASA’s Nancy Grace Roman Space Telescope, taken in October 2026. It shows a star-studded stretch of the Carina Nebula Complex, about 7,600 light-years away, in a mosaic of more than a billion pixels that Roman gathered in about nine hours.',
     'Near the center sits a bubble called Gum 31. Massive stars inside it pour out so much high-energy radiation that they have carved the surrounding gas into a hollow. Around it, millions of stars, each with Roman’s spiky diffraction pattern, are scattered across billowing clouds of gas and dust.',
     'Roman sees in infrared light, which slips through dust that blocks ordinary telescopes, so more of the nebula’s structure shows. The black blocks along the edges are simply where Roman’s field of view ends. Later, its Galactic Plane Survey will map the whole nebula and the 10,000-light-year stretch of spiral arm it lies in.'],
    'A wide field of countless stars over billowing orange and brown clouds, with a rounded bluish bubble near the center and black blocks along the left and right edges.',
    ['Roman’s camera has 18 detectors, so each pointing takes in at least 100 times more sky than Hubble’s infrared camera. That wide view is what let it photograph this much of the nebula in about nine hours.'],
    {'blue': ['F062', 'F087'], 'green': ['F106', 'F129'], 'red': ['F158', 'F184', 'F213']},
    'Roman’s Wide Field Instrument in seven filters, from red light (0.62 microns) to near-infrared (2.13 microns): the two shortest shown in blue, the next two in green and the three longest in red.',
    'Car', '10:36:59.0', '-58:37:00.0',
    'The frame covers about 1.4 × 0.8 degrees of sky, roughly 180 light-years across at the nebula, according to NASA. Its light set out about 7,600 years before reaching the telescope.',
    'Observed 23 October 2026; about 9 hours in all (source figures).', 'A small mosaic of several Roman pointings (source).'),

  roman('large-magellanic-cloud', 'STScI-01M912A0QA0JKBN3A99GAVHWZQ.jpg', 6000, 3583, 'galaxy',
    'The crowded bar of the Large Magellanic Cloud', 'The bar of the Large Magellanic Cloud, one of the first images from NASA’s Nancy Grace Roman Space Telescope',
    'Large Magellanic Cloud, LMC Bar · constellation Dorado · about 163,000 light-years away (source figure)',
    CREDIT('Alyssa Pagan (STScI), Joseph DePasquale (STScI), Robert Hurt (Caltech/IPAC), Dario Fadda (STScI), Maxime Rizzo (NASA-GSFC), Rachel Akeson (Caltech/IPAC), Andrea Bellini (STScI)'),
    ['Somewhere between 10 and 15 million stars are packed into this view of the Large Magellanic Cloud, a small galaxy that orbits the Milky Way about 163,000 light-years away. It is one of the first images from NASA’s Nancy Grace Roman Space Telescope.',
     'The Roman team first pointed at the galaxy to calibrate the telescope, then spent extra time on its dense central bar. Roman watched for about 28 hours through all eight of its filters and collected 1.4 terabytes of data.',
     'Among the crowd are variable stars that brighten and dim on a regular rhythm, tight star clusters and, far beyond, background galaxies. The wispy S-shaped cloud at lower right is the glowing nebula LHA 120-N 119, with the dense cluster NGC 1916 just to its left. The brightest stars show Roman’s 12-pointed diffraction spikes.'],
    'An enormous, dense field of stars with 12-pointed spikes on the brightest ones, and a faint S-shaped cloud of glowing gas at lower right, inside a jagged black border.',
    ['Seen from Earth, the whole Large Magellanic Cloud covers a patch of southern sky about twice as tall and ten times as wide as the full Moon, so even this huge frame shows only its bar.'],
    {'blue': ['F062'], 'cyan': ['F087', 'F106'], 'green': ['F146', 'F158'], 'orange': ['F184'], 'red': ['F213']},
    'Roman’s Wide Field Instrument in seven filters, from red light (0.62 microns) to near-infrared (2.13 microns), shown from blue (shortest) through cyan, green and orange to red (longest).',
    'Dor', '05:26:41.19', '-69:11:09.15',
    'The frame covers about 1.6 × 1.0 degrees of sky, roughly 4,600 light-years across at the galaxy, according to NASA. Its light set out about 163,000 years before reaching the telescope.',
    'Observed 9–10 November 2026; about 28 hours in all eight filters (source figures).', 'A mosaic of several Roman pointings (source).'),

  roman('fornax-a', 'STScI-01M90ZZTSTZEH4SZN6SVCJZVN4.jpg', 7559, 4994, 'galaxy',
    'Fornax A and NGC 1317, an odd couple', 'The galaxies Fornax A (NGC 1316) and NGC 1317, one of the first images from NASA’s Nancy Grace Roman Space Telescope',
    'Fornax A, NGC 1316, NGC 1317 · constellation Fornax · about 60 to 65 million light-years away (source figures)',
    CREDIT(TEAM),
    ['NASA calls these two a galactic odd couple. In the middle is Fornax A, also called NGC 1316, a large lenticular galaxy: a smooth, disc-shaped galaxy without spiral arms. Just right of center is NGC 1317, a textbook spiral. They lie about 65 million light-years away.',
     'Fornax A is wrapped in a haze of stars and faint concentric shells. Those shells hint at a messy past of mergers with other galaxies. It is busy in other ways too: it has hosted an unusual number of type Ia supernovae, and the black hole at its center blasts out lobes that radio telescopes can see.',
     'Roman caught both galaxies in a single frame in about nine hours. According to NASA, other telescopes would need more than a hundred images, stitched together over more than a month, to cover the same area. Zoom in and a ring of young stars circles the spiral’s core.'],
    'A large, smooth elliptical-looking galaxy surrounded by faint shells, next to a smaller face-on spiral galaxy, with bright foreground stars showing long spikes.',
    ['Fornax A is one of the brightest radio sources in the southern sky. Its radio lobes stretch far beyond the edges of this picture and can’t be seen in infrared light at all.'],
    {'blue': ['F062'], 'green': ['F158'], 'red': ['F213'], 'brightness detail (no color)': ['F146']},
    'Roman’s Wide Field Instrument in four filters: red light (0.62 microns) in blue, 1.58 microns in green and 2.13 microns in red, with the wide 1.46-micron filter adding brightness and detail.',
    'For', '03:22:41.7', '-37:12:30',
    'The frame spans about 55 × 37 arcminutes, roughly 960,000 light-years across at these galaxies, according to NASA. Their light set out about 60 to 65 million years before reaching the telescope (NASA gives both figures).',
    'Observed 10 November 2026; about 9 hours (source figure).', 'A single Roman pointing, made from dozens of slightly shifted exposures that fill the gaps between its detectors (source).'),

  roman('abell-3128', 'STScI-01M8YEM6DKGDVYNZAXYC0F3DBX.jpg', 7750, 5250, 'galaxy',
    'Abell 3128 and the cosmic web', 'A deep field centered on the galaxy cluster Abell 3128, one of the first images from NASA’s Nancy Grace Roman Space Telescope',
    'Abell 3128 · galaxy cluster · constellation Horologium · about 800 million light-years away (source figure)',
    CREDIT('Robert Hurt (Caltech/IPAC), Alyssa Pagan (STScI), Joseph DePasquale (STScI), Dario Fadda (STScI), Vihang Mehta (Caltech/IPAC), Maxime Rizzo (NASA-GSFC)', 'NASA, Caltech/IPAC, STScI'),
    ['Almost every speck in this picture is a galaxy. The deep field is centered on Abell 3128, a cluster of a few hundred galaxies about 800 million light-years away, and behind it sit hundreds of thousands more. Only a handful of objects are stars in our own galaxy; they’re the ones with long diffraction spikes.',
     'Those spikes come from light interacting with Roman’s main mirror and the struts that hold its secondary mirror. This was the only one of Roman’s first images to also record spectra, splitting each object’s light by wavelength to reveal how far away it is and what it’s made of.',
     'The view is a small piece of the cosmic web, the vast network of galaxies that fills the universe. During its High-Latitude Wide-Area Survey, Roman will map far larger stretches of it to study dark matter and dark energy. NASA says showing that survey at full resolution would take more than half a million 4K TVs.'],
    'A dark field crowded with small galaxies in pink, lavender, icy blue and orange, a few foreground stars with long spikes, and some galaxies smeared into arcs.',
    ['Look for a galaxy with a tail of streaks like a jellyfish, and for galaxies stretched into thin arcs. Those arcs are gravitational lensing: the cluster’s mass bends the light of galaxies far behind it.'],
    {'blue': ['F062'], 'green': ['F106'], 'red': ['F158', 'F213'], 'brightness detail (no color)': ['F146']},
    'Roman’s Wide Field Instrument in five filters: red light (0.62 microns) in blue, 1.06 microns in green and the two longest in red, with the wide 1.46-micron filter adding brightness and detail. Its grism, which spreads light into spectra, isn’t part of the color picture.',
    'Hor', '03:30:00', '-52:35:46',
    'The frame covers about 1.1 × 0.8 degrees of sky, roughly 15 million light-years across at the cluster, according to NASA. The cluster’s light set out about 800 million years before reaching the telescope.',
    'Observed 26–27 October 2026 (source).', 'A deep field from several Roman exposures (source).'),

  roman('galactic-center', 'STScI-01M91239P2E7R443PXVB8R7Y3H.jpg', 3617, 4000, 'star',
    'Roman’s view of the Milky Way’s heart', 'The crowded center of the Milky Way, one of the first images from NASA’s Nancy Grace Roman Space Telescope',
    'Milky Way center · constellation Sagittarius · about 26,000 light-years away (source figure)',
    CREDIT(TEAM),
    ['About 300 million stars fill this mosaic of the center of our own galaxy, roughly 26,000 light-years away in the direction of Sagittarius. It is one of the first images from NASA’s Nancy Grace Roman Space Telescope, stitched together from 28 of its fields of view.',
     'The fiery orange glow left of center marks the galaxy’s heart, where a supermassive black hole sits. A wispy brown band of dust crosses the middle, and darker lanes branch off it like tree limbs.',
     'According to NASA, no other telescope combines a view this wide with infrared vision sharp enough to pick out individual stars here. Roman will come back to part of this region again and again for its Galactic Bulge Time-Domain Survey. By watching hundreds of millions of stars, it should catch tiny flickers caused by planets, distant stars, small icy bodies in the outer solar system and lone black holes passing in front of them.'],
    'A vast, dense field of stars with a fiery orange glow left of center and a band of brown dust crossing the middle, branching into darker lanes.',
    ['Zoom in to find two planetary nebulae near the upper left, star-forming regions at upper right and near the middle, and a Herbig-Haro object, a jet from a newborn star, at lower right.'],
    {'blue': ['F062', 'F106'], 'green': ['F158'], 'red': ['F184', 'F213']},
    'Roman’s Wide Field Instrument in five filters, from red light (0.62 microns) to near-infrared (2.13 microns): the two shortest in blue, 1.58 microns in green and the two longest in red.',
    'Sgr', '17:45:40.04', '-29:00:28.10',
    'The mosaic covers about 3.4 × 3.4 degrees of sky, roughly 1,600 light-years across at the galaxy’s center, according to NASA. Its light set out about 26,000 years before reaching the telescope.',
    'Observed on 7–8, 12 and 19–20 October 2026 (source).', 'A mosaic of 28 Roman fields of view (source).'),

  roman('orion-nebula', 'STScI-01M912197P56F57W76FA1F75HH.jpg', 6695, 7000, 'nebula',
    'The Orion Nebula, through Roman’s eyes', 'The Orion Nebula, one of the first images from NASA’s Nancy Grace Roman Space Telescope',
    'Orion Nebula, Messier 42, NGC 1976 · constellation Orion · about 1,400 light-years away (source figure)',
    CREDIT('Joseph DePasquale (STScI), Robert Hurt (Caltech/IPAC), Alyssa Pagan (STScI), Dario Fadda (STScI), Maxime Rizzo (NASA-GSFC)'),
    ['The Orion Nebula, about 1,400 light-years away, is the closest big star factory to Earth, and here it is in one of the first images from NASA’s Nancy Grace Roman Space Telescope. Roman stitched together eight fields of view in 11 hours, squeezed into a gap in its testing schedule.',
     'Thousands of stars speckle the swirling gas and dust, most of them amber, with a few big icy-blue ones. In the middle, winds from the hot stars at the core have carved a large, dust-free bowl that NASA calls the Main Chasm.',
     'Zoom in and there’s more. Young stars still buried in dust fire jets into the surrounding gas, and the protostar HOPS 99 sits at upper right. Look through the dust and you can even spot a spiral galaxy far beyond the nebula that no one had cataloged before. NASA says earlier telescopes would have needed up to a few weeks to match this view.'],
    'Swirling clouds of gas and dust speckled with thousands of amber stars and a few large blue ones with 12-pointed spikes, around a wide, dark, dust-free opening in the center.',
    ['To the unaided eye, the Orion Nebula is the fuzzy middle “star” of Orion’s sword, below the three stars of his belt. It is one of the few nebulae you can see without a telescope.'],
    {'blue': ['F062'], 'green': ['F106'], 'red': ['F213'], 'brightness detail (no color)': ['F146']},
    'Roman’s Wide Field Instrument in four filters: red light (0.62 microns) in blue, 1.06 microns in green and 2.13 microns in red, with the wide 1.46-micron filter adding brightness and detail.',
    'Ori', '05:35:22.27', '-05:24:29.63',
    'The mosaic covers about 1.7 × 1.8 degrees of sky, roughly 42 light-years across at the nebula, according to NASA. Its light set out about 1,400 years before reaching the telescope.',
    'Observed 8 October 2026; about 11 hours (source figure).', 'A mosaic of eight Roman fields of view (source).'),
]

def big_enough(w, h):
    long, short = max(w, h), min(w, h)
    return short >= 1440 if long / short <= 1.05 else long >= 1920 and short >= 1080

def main():
    idx_path = os.path.join(COL, 'index.json')
    idx = json.load(open(idx_path, encoding='utf-8'))
    by_id = {e['id']: i for i, e in enumerate(idx)}
    for r in PHOTOS:
        r = dict(r)
        assert big_enough(r['img']['pubW'], r['img']['pubH']), r['id']
        words = sum(len(p.split()) for p in r['story'])
        assert 110 <= words <= 190, (r['id'], words)
        tel, sky = r.pop('tel'), r.pop('sky')
        rec = {'captureDate': None, 'captureShort': None, 'labels': [], **r, 'sky': sky}
        json.dump(rec, open(os.path.join(COL, 'photos', f"{rec['id']}.json"), 'w', encoding='utf-8'), ensure_ascii=False)
        entry = {'id': rec['id'], 'cat': rec['cat'], 'org': rec['org'], 'title': rec['title'], 'thumb': rec['img']['thumb'],
                 'y': '2026', 'q': f"{rec['celestial']} {rec['caption']} Roman Space Telescope", 'tel': tel,
                 'con': sky['con'], 'ra': sky['ra'], 'dec': sky['dec']}
        if entry['id'] in by_id: idx[by_id[entry['id']]] = entry
        else: idx.append(entry)
        print(f"{rec['id']}: {words} words, display {rec['img']['pubW']}×{rec['img']['pubH']}")
    json.dump(idx, open(idx_path, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))

if __name__ == '__main__':
    main()
