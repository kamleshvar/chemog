CHAPTER = {
    "slug": "haloalkanes-and-haloarenes",
    "number": 6,
    "unit_label": "Unit VI",
    "title": "Haloalkanes and Haloarenes",
    "marks": 6,
    "minutes": 18,
    "accent": "#5c8a0e",
    "tagline": "One halogen atom can make a molecule eager to swap partners — unless that halogen is bolted to a benzene ring, where it refuses to move.",
    "emblem": r'''
<svg viewBox="0 0 240 240" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="A benzene ring joined to a bright halogen atom">
  <circle cx="120" cy="120" r="104" fill="rgba(255,255,255,0.10)" stroke="rgba(255,255,255,0.55)" stroke-width="2" stroke-dasharray="4 8"/>
  <path d="M120 52 L179 86 L179 154 L120 188 L61 154 L61 86 Z" fill="none" stroke="#fff" stroke-width="5" stroke-linejoin="round"/>
  <circle cx="120" cy="120" r="38" fill="none" stroke="rgba(255,255,255,0.55)" stroke-width="4"/>
  <line x1="179" y1="120" x2="204" y2="120" stroke="#e6ff4d" stroke-width="5" stroke-linecap="round"/>
  <circle cx="209" cy="120" r="19" fill="#e6ff4d"/>
  <text x="209" y="127" text-anchor="middle" font-family="Instrument Sans, sans-serif" font-size="21" font-weight="700" fill="#0f1b2d">X</text>
  <g fill="#fff" opacity="0.8">
    <circle cx="120" cy="120" r="5"/><circle cx="161" cy="98" r="3.4"/><circle cx="161" cy="142" r="3.4"/>
  </g>
  <path d="M44 170 l4 9 9 4 -9 4 -4 9 -4 -9 -9 -4 9 -4 z" fill="#e6ff4d"/>
  <path d="M204 54 l3 6 6 3 -6 3 -3 6 -3 -6 -6 -3 6 -3 z" fill="rgba(255,255,255,0.8)"/>
</svg>''',
    "hook": [
        "Put 1-bromobutane in one test tube and chlorobenzene in another, add the same aqueous silver nitrate, and wait. The first begins to cloud within minutes as silver bromide separates; the second stares back at you, unchanged for hours. Same halogen family, same polar bond — two completely different appetites for reaction.",
        "The difference is where the halogen sits. On a saturated carbon it is a good leaving group, and a nucleophile can walk in behind it. On a benzene ring the carbon is $sp^2$, the lone pairs on the halogen leak into the ring, and the C–X bond acquires partial double-bond character. That one structural detail decides how these compounds are made, how they react, and why some of them became environmental villains.",
    ],
    "objectives": [
        "classify and name haloalkanes and haloarenes using IUPAC and common conventions",
        "explain how the polarity and strength of the C–X bond control reactivity and physical properties",
        "write SN1, SN2 and β-elimination mechanisms, and predict the major product with its stereochemistry",
        "account for the unreactivity of the aryl C–X bond and for the ortho/para-directing effect of halogen on a ring",
        "describe the preparation, uses and environmental cost of chloroform, iodoform, DDT and the freons",
    ],
    "sections": [
        {
            "id": "the-carbon-halogen-bond",
            "kicker": "6.1",
            "title": "The carbon–halogen bond",
            "blocks": [
                {"t": "lead", "h": r"A <b>haloalkane</b> is a compound in which one or more hydrogen atoms of an alkane have been replaced by a halogen. When the halogen is attached directly to an $sp^2$ carbon of an aromatic ring, the compound is a <b>haloarene</b>. The two families look similar on paper. In the flask they behave like distant cousins."},
                {"t": "p", "h": r"Haloalkanes are classified by how many halogens they carry, and by how many carbon atoms surround the carbon that holds the halogen. A carbon attached to one other carbon is <b>primary</b> (1°), one attached to two is <b>secondary</b> (2°), and one attached to three is <b>tertiary</b> (3°). Two halogens on the same carbon give a <b>geminal</b> dihalide; on adjacent carbons they give a <b>vicinal</b> dihalide."},
                {"t": "table", "head": ["Class", "General formula", "Example"], "rows": [
                    ["Monohaloalkane", r"$\ce{R-X}$", r"1-bromopropane, $\ce{CH3CH2CH2Br}$"],
                    ["Geminal dihalide", r"$\ce{R-CHX2}$", r"1,1-dibromoethane"],
                    ["Vicinal dihalide", r"$\ce{-CHX-CHX-}$", r"1,2-dibromoethane"],
                    ["Trihaloalkane", r"$\ce{CHX3}$", r"bromoform, $\ce{CHBr3}$"],
                    ["Tetrahaloalkane", r"$\ce{CX4}$", r"carbon tetrachloride, $\ce{CCl4}$"],
                    ["Haloarene", r"$\ce{Ar-X}$", r"chlorobenzene, $\ce{C6H5Cl}$"],
                ], "cap": "The first five are aliphatic; the last has the halogen on an aromatic $sp^2$ carbon. The classification matters because the C–X bond is not the same in the two families."},
                {"t": "p", "h": r"In <b>IUPAC nomenclature</b> the halogen is a prefix (fluoro-, chloro-, bromo-, iodo-) on the longest carbon chain that contains it. Number the chain to give the halogen the lowest possible locant, and list prefixes alphabetically. Common names put the alkyl group first and the halide second: <b>isopropyl bromide</b> is 2-bromopropane, <b>tert-butyl bromide</b> is 2-bromo-2-methylpropane, and <b>benzyl bromide</b> is (bromomethyl)benzene — not a haloarene, because the halogen sits on a $sp^3$ carbon next to the ring."},
                {"t": "table", "head": ["Common name", "IUPAC name", "Structure"], "rows": [
                    ["n-propyl bromide", "1-bromopropane", r"$\ce{CH3CH2CH2Br}$"],
                    ["isopropyl bromide", "2-bromopropane", r"$\ce{(CH3)2CHBr}$"],
                    ["n-butyl bromide", "1-bromobutane", r"$\ce{CH3CH2CH2CH2Br}$"],
                    ["sec-butyl bromide", "2-bromobutane", r"$\ce{CH3CH2CH(Br)CH3}$"],
                    ["isobutyl bromide", "1-bromo-2-methylpropane", r"$\ce{(CH3)2CHCH2Br}$"],
                    ["tert-butyl bromide", "2-bromo-2-methylpropane", r"$\ce{(CH3)3CBr}$"],
                    ["allyl bromide", "3-bromoprop-1-ene", r"$\ce{CH2=CHCH2Br}$"],
                    ["vinyl bromide", "bromoethene", r"$\ce{CH2=CHBr}$"],
                ], "cap": "Learn these eight by sight. Examiners use the common names freely, then ask you to supply the IUPAC name or the structure."},
                {"t": "key", "title": "The bond is polar — and that is the whole story", "h": r"Halogens are more electronegative than carbon, so the C–X bond is polar: carbon carries a partial positive charge ($\delta+$) and the halogen a partial negative charge ($\delta-$). That electron-poor carbon is exactly what a <b>nucleophile</b> — a species with a lone pair or a negative charge — attacks. The halogen leaves with the bonding electrons as $\ce{X-}$."},
                {"t": "p", "h": r"Bond strength falls down the group: $\ce{C-F > C-Cl > C-Br > C-I}$. Carbon and fluorine are both small, and their $2p$ orbitals overlap efficiently, so the C–F bond is exceptionally strong. Iodine is large and its $5p$ orbital overlaps poorly with carbon’s $2p$, so the C–I bond is the weakest. Reactivity in nucleophilic substitution therefore runs the other way: <b>RI > RBr > RCl > RF</b>, because the weakest bond also gives the best leaving group."},
                {"t": "fig", "cap": r"2-Bromobutane is chiral: the carbon bearing Br is attached to four different groups ($\ce{CH3}$, $\ce{C2H5}$, H and Br). Its two enantiomers are non-superimposable mirror images, like left and right hands.", "svg": r'''<svg class="fg" viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Two mirror-image enantiomers of 2-bromobutane">
  <line x1="320" y1="44" x2="320" y2="294" class="dash" opacity="0.55"/>
  <text x="320" y="32" text-anchor="middle" class="lbl-s">mirror plane</text>
  <g>
    <line x1="190" y1="170" x2="190" y2="96" class="line"/>
    <line x1="190" y1="170" x2="190" y2="250" class="line"/>
    <line x1="190" y1="170" x2="258" y2="142" class="line"/>
    <line x1="190" y1="170" x2="122" y2="198" class="dash"/>
    <path d="M190 170 L254 128 L266 158 Z" fill="var(--accent)" opacity="0.9"/>
    <circle cx="190" cy="170" r="4" fill="currentColor"/>
    <text x="190" y="86" text-anchor="middle" class="lbl">CH₃</text>
    <text x="190" y="272" text-anchor="middle" class="lbl">C₂H₅</text>
    <text x="282" y="132" class="lbl">Br</text>
    <text x="96" y="212" class="lbl">H</text>
    <text x="190" y="306" text-anchor="middle" class="note">one enantiomer</text>
  </g>
  <g>
    <line x1="450" y1="170" x2="450" y2="96" class="line"/>
    <line x1="450" y1="170" x2="450" y2="250" class="line"/>
    <line x1="450" y1="170" x2="382" y2="142" class="line"/>
    <line x1="450" y1="170" x2="518" y2="198" class="dash"/>
    <path d="M450 170 L386 128 L374 158 Z" fill="var(--accent)" opacity="0.9"/>
    <circle cx="450" cy="170" r="4" fill="currentColor"/>
    <text x="450" y="86" text-anchor="middle" class="lbl">CH₃</text>
    <text x="450" y="272" text-anchor="middle" class="lbl">C₂H₅</text>
    <text x="356" y="132" class="lbl">Br</text>
    <text x="542" y="212" class="lbl">H</text>
    <text x="450" y="306" text-anchor="middle" class="note">its mirror image</text>
  </g>
</svg>'''},
                {"t": "p", "h": r"A molecule that is not superimposable on its mirror image is <b>chiral</b>; the two mirror-image forms are <b>enantiomers</b>. They have identical boiling points, densities and solubilities, but they rotate plane-polarised light in opposite directions. A 50 : 50 mixture of the two is a <b>racemic mixture</b>; the rotations cancel and the mixture is optically inactive. Racemisation is the fingerprint of an SN1 reaction, as you will see in section 6.3."},
                {"t": "p", "h": r"<b>Physical properties.</b> For the same halogen, boiling point rises with chain length. Among isomeric haloalkanes it <em>falls</em> with branching, because a compact molecule has less surface contact. For the same alkyl group, boiling point follows molar mass and van der Waals attraction: $\ce{RI > RBr > RCl > RF}$. Haloarenes boil higher than haloalkanes of similar mass (chlorobenzene 405 K, 1-chlorobutane 351 K) because the ring is more polarisable. Bromides and iodides are denser than water; monofluorides and monochlorides are usually less dense. All are only sparingly soluble in water but dissolve readily in organic solvents."},
                {"t": "check", "q": "Which compound has the highest boiling point?", "opts": ["1-bromobutane", "2-bromobutane", "2-bromo-2-methylpropane", "1-chlorobutane"], "ans": 0, "why": r"All three bromobutanes have the same molar mass, but branching reduces surface contact and lowers the boiling point, so the unbranched 1-bromobutane wins. 1-Chlorobutane is lighter and has weaker van der Waals forces than any bromide."},
                {"t": "recall", "q": "The C–F bond is the strongest carbon–halogen bond, yet fluorides are the least reactive haloalkanes in substitution. Why?", "a": r"Reactivity depends on how easily the C–X bond breaks, not on how strong it is. The C–F bond is strong because the small $2p$ orbitals overlap well, so $\ce{F-}$ is a poor leaving group; the C–I bond is weak and $\ce{I-}$ leaves easily, making iodides the most reactive."},
            ],
        },
        {
            "id": "making-haloalkanes",
            "kicker": "6.2",
            "title": "Making the bond: alcohols and hydrocarbons",
            "blocks": [
                {"t": "p", "h": r"There are two broad routes to a haloalkane: replace the –OH of an alcohol, or replace a hydrogen of a hydrocarbon. The first is cleaner and more controllable; the second is cheaper but less selective."},
                {"t": "p", "h": r"With hydrogen halides, an alcohol gives the haloalkane and water. The order of reactivity is $\ce{HI > HBr > HCl}$, and for the alcohol it is $3^\circ > 2^\circ > 1^\circ$, because the reaction passes through a carbocation-like transition state. HCl alone is sluggish, so it is used with anhydrous $\ce{ZnCl2}$ — the <b>Lucas reagent</b>."},
                {"t": "formula", "tex": r"\ce{CH3CH2OH + HBr ->[\Delta] CH3CH2Br + H2O}", "note": r"Reflux the alcohol with concentrated HBr. For chlorides, use concentrated HCl with anhydrous $\ce{ZnCl2}$; for iodides, warm with KI and concentrated $\ce{H3PO4}$."},
                {"t": "p", "h": r"Phosphorus halides do the same job without strong acid. $\ce{PBr3}$ (made in situ from red phosphorus and bromine) converts an alcohol to a bromide, $\ce{3CH3CH2OH + PBr3 -> 3CH3CH2Br + H3PO3}$; $\ce{PCl3}$ gives a chloride; and $\ce{PCl5}$ gives a chloride along with phosphoryl chloride, $\ce{CH3CH2OH + PCl5 -> CH3CH2Cl + POCl3 + HCl}$. $\ce{PBr3}$ is especially useful for primary and secondary alcohols because it does not usually cause rearrangement, whereas $\ce{PCl5}$ is more vigorous and can give side products."},
                {"t": "key", "title": "Why thionyl chloride is the reagent of choice", "h": r"$\ce{SOCl2}$ converts an alcohol to a chloride and produces only gaseous by-products: $\ce{SO2}$ and $\ce{HCl}$. They bubble out of the reaction mixture, so the alkyl chloride is left behind and is easy to purify. There is no phosphorus-containing mess to wash away, and the reaction is clean and high-yielding."},
                {"t": "formula", "tex": r"\ce{CH3CH2OH + SOCl2 -> CH3CH2Cl + SO2 + HCl}", "note": r"Both by-products are gases at room temperature, so they escape. This is why $\ce{SOCl2}$ is preferred over $\ce{PCl5}$ or $\ce{PCl3}$ in the laboratory."},
                {"t": "p", "h": r"Hydrocarbons can also be halogenated. Alkanes react with $\ce{Cl2}$ or $\ce{Br2}$ in ultraviolet light or at high temperature by a <b>free-radical substitution</b>. The reaction is not very selective: chlorination of propane gives both 1-chloropropane and 2-chloropropane, with the secondary product favoured because the secondary radical is more stable. Bromination is much more selective for the more substituted carbon."},
                {"t": "steps", "items": [
                    {"h": r"<b>Initiation.</b> Ultraviolet light splits the halogen molecule into two atoms: $\ce{Cl2 ->[h\nu] 2Cl^.}$"},
                    {"h": r"<b>Propagation.</b> A chlorine atom abstracts a hydrogen from the alkane, making an alkyl radical; that radical then takes a chlorine atom from $\ce{Cl2}$, regenerating $\ce{Cl^.}$: $\ce{Cl^. + CH4 -> CH3^. + HCl}$, then $\ce{CH3^. + Cl2 -> CH3Cl + Cl^.}$"},
                    {"h": r"<b>Termination.</b> Two radicals combine and the chain stops: $\ce{2Cl^. -> Cl2}$, $\ce{CH3^. + Cl^. -> CH3Cl}$, $\ce{2CH3^. -> C2H6}$."},
                ]},
                {"t": "p", "h": r"Arenes are halogenated by <b>electrophilic substitution</b>, not by radical attack. Benzene with chlorine and a Lewis acid such as $\ce{FeCl3}$ (or $\ce{AlCl3}$) gives chlorobenzene; bromine with $\ce{FeBr3}$ gives bromobenzene. The Lewis acid polarises the halogen and generates the electrophile."},
                {"t": "p", "h": r"Two halogen-exchange reactions are worth memorising. The <b>Finkelstein reaction</b> treats a primary or secondary chloride or bromide with NaI in dry acetone; the insoluble NaBr or NaCl precipitates, pushing the equilibrium towards the iodide. The <b>Swarts reaction</b> uses a metal fluoride — $\ce{AgF}$, $\ce{Hg2F2}$ or $\ce{SbF3}$ — to convert a chloride or bromide into a fluoride. Aryl halides are made through diazonium salts: <b>Sandmeyer</b> (Cu(I) halide in HX), <b>Gattermann</b> (copper powder in HCl or HBr) and <b>Balz–Schiemann</b> (diazonium tetrafluoroborate, heated) are the standard routes."},
                {"t": "ex", "title": "Ethanol to bromoethane — and why not just HCl?", "q": r"Starting from ethanol, how would you prepare (a) bromoethane and (b) chloroethane? In each case name the reagent and condition, and say why $\ce{SOCl2}$ is preferred over $\ce{PCl5}$ for the chloride.", "steps": [
                    {"h": r"<b>(a) Bromoethane.</b> Reflux ethanol with concentrated HBr, or with $\ce{PBr3}$ made in situ: $\ce{CH3CH2OH + HBr ->[\Delta] CH3CH2Br + H2O}$. Distil the product as it forms; it boils at 311 K."},
                    {"h": r"<b>(b) Chloroethane.</b> Use $\ce{SOCl2}$: $\ce{CH3CH2OH + SOCl2 -> CH3CH2Cl + SO2 + HCl}$. The alcohol must be dry; water would waste the reagent."},
                    {"h": r"<b>Why $\ce{SOCl2}$?</b> Both by-products are gases, so they leave the flask and the chloroethane needs only distillation. With $\ce{PCl5}$ the by-product $\ce{POCl3}$ is a liquid that contaminates the product and requires extra washing."},
                ], "ans": r"Bromoethane: HBr (reflux) or $\ce{PBr3}$. Chloroethane: $\ce{SOCl2}$, because $\ce{SO2}$ and HCl escape as gases and the product is easy to purify."},
            ],
        },
        {
            "id": "substitution-and-elimination",
            "kicker": "6.3",
            "title": "Substitution, elimination and the carbocation",
            "blocks": [
                {"t": "lead", "h": r"A nucleophile can attack the electron-poor carbon of a haloalkane in two quite different ways. In <b>SN2</b> it attacks from behind the leaving group in a single concerted step. In <b>SN1</b> the halogen leaves first, a <b>carbocation</b> forms, and the nucleophile arrives afterwards. The substrate decides which path is available, and the path decides the stereochemistry."},
                {"t": "steps", "items": [
                    {"h": r"The nucleophile $\ce{Nu-}$ approaches the carbon from the side <b>opposite</b> the halogen, along the C–X axis. The carbon is $sp^3$; the attacking pair of electrons begins to form a new bond."},
                    {"h": r"As the C–Nu bond forms, the C–X bond stretches. The carbon passes through a <b>five-coordinate transition state</b> in which the three remaining groups lie in a plane and Nu and X occupy the two axial positions. This is the highest-energy point of the profile."},
                    {"h": r"The C–X bond breaks, $\ce{X-}$ leaves, and the three groups flip through the plane like an umbrella turning inside out. The product has <b>inverted configuration</b> at carbon — the <b>Walden inversion</b>."},
                ]},
                {"t": "fig", "cap": r"SN2 at a chiral carbon. The nucleophile attacks from the back, the three other groups pass through a planar transition state, and the product is inverted — the umbrella turns inside out.", "svg": r'''<svg class="fg" viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Backside attack and umbrella inversion in an SN2 reaction">
  <defs>
    <marker id="c06-arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0 0 L10 5 L0 10 z" fill="var(--accent)"/>
    </marker>
  </defs>
  <rect x="18" y="54" width="184" height="206" rx="14" class="paper"/>
  <rect x="220" y="54" width="200" height="206" rx="14" class="paper"/>
  <rect x="438" y="54" width="184" height="206" rx="14" class="paper"/>
  <text x="110" y="42" text-anchor="middle" class="lbl-s">backside attack</text>
  <text x="320" y="42" text-anchor="middle" class="lbl-s">transition state</text>
  <text x="530" y="42" text-anchor="middle" class="lbl-s">inverted product</text>
  <!-- panel 1 -->
  <text x="44" y="176" class="lbl" style="fill:var(--accent)">Nu⁻</text>
  <path d="M70 168 H104" class="acc" marker-end="url(#c06-arr)"/>
  <line x1="120" y1="170" x2="120" y2="116" class="line"/>
  <line x1="120" y1="170" x2="92" y2="204" class="line"/>
  <line x1="120" y1="170" x2="148" y2="204" class="line"/>
  <line x1="120" y1="170" x2="174" y2="170" class="line"/>
  <text x="120" y="108" text-anchor="middle" class="lbl">H</text>
  <text x="82" y="220" text-anchor="middle" class="lbl">H</text>
  <text x="158" y="220" text-anchor="middle" class="lbl">H</text>
  <text x="186" y="176" class="lbl">X</text>
  <circle cx="120" cy="170" r="4" fill="currentColor"/>
  <text x="110" y="244" text-anchor="middle" class="note">Nu approaches X from behind</text>
  <!-- panel 2 -->
  <text x="236" y="176" class="lbl" style="fill:var(--accent)">Nu</text>
  <line x1="262" y1="170" x2="282" y2="170" class="dash"/>
  <line x1="320" y1="170" x2="320" y2="112" class="line"/>
  <line x1="320" y1="170" x2="292" y2="204" class="line"/>
  <line x1="320" y1="170" x2="348" y2="204" class="line"/>
  <line x1="320" y1="170" x2="358" y2="170" class="dash"/>
  <text x="320" y="104" text-anchor="middle" class="lbl">H</text>
  <text x="282" y="220" text-anchor="middle" class="lbl">H</text>
  <text x="358" y="220" text-anchor="middle" class="lbl">H</text>
  <text x="374" y="176" class="lbl">X</text>
  <circle cx="320" cy="170" r="4" fill="currentColor"/>
  <text x="320" y="244" text-anchor="middle" class="note">three groups in one plane</text>
  <!-- panel 3 -->
  <text x="458" y="176" class="lbl" style="fill:var(--accent)">Nu</text>
  <line x1="484" y1="170" x2="500" y2="170" class="line"/>
  <line x1="514" y1="170" x2="514" y2="216" class="line"/>
  <line x1="514" y1="170" x2="486" y2="136" class="line"/>
  <line x1="514" y1="170" x2="542" y2="136" class="line"/>
  <line x1="514" y1="170" x2="572" y2="170" class="dash"/>
  <text x="514" y="234" text-anchor="middle" class="lbl">H</text>
  <text x="474" y="128" text-anchor="middle" class="lbl">H</text>
  <text x="554" y="128" text-anchor="middle" class="lbl">H</text>
  <text x="592" y="176" class="lbl">X</text>
  <circle cx="514" cy="170" r="4" fill="currentColor"/>
  <text x="530" y="244" text-anchor="middle" class="note">umbrella flipped</text>
</svg>'''},
                {"t": "steps", "items": [
                    {"h": r"The C–X bond breaks first, heterolytically, and the halogen leaves with both bonding electrons. A planar $sp^2$ <b>carbocation</b> is left behind. This slow ionisation is the rate-determining step."},
                    {"h": r"The nucleophile can now attack the empty $p$ orbital from <b>either face</b> of the planar carbocation, with equal probability."},
                    {"h": r"If the carbocation is chiral, attack from the two faces gives the two enantiomers in equal amounts — a <b>racemic mixture</b>. A hydride or alkyl shift may also occur before the nucleophile arrives, giving a rearranged product."},
                ]},
                {"t": "fig", "cap": r"Energy profiles for the two mechanisms. SN2 has a single barrier; SN1 has two, with a carbocation intermediate sitting in the shallow well between them. The taller barrier in each case is the rate-determining step.", "svg": r'''<svg class="fg" viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Energy profiles comparing SN1 and SN2 reactions">
  <g class="g-grid">
    <line x1="86" y1="270" x2="588" y2="270"/><line x1="86" y1="206" x2="588" y2="206"/><line x1="86" y1="142" x2="588" y2="142"/><line x1="86" y1="78" x2="588" y2="78"/>
    <line x1="186" y1="46" x2="186" y2="292"/><line x1="336" y1="46" x2="336" y2="292"/><line x1="486" y1="46" x2="486" y2="292"/>
  </g>
  <line x1="86" y1="46" x2="86" y2="292" class="thin"/>
  <line x1="86" y1="292" x2="588" y2="292" class="thin"/>
  <path d="M96 244 C150 240 184 156 232 132 C280 108 318 196 372 214 C430 232 500 234 570 238" fill="none" stroke="var(--accent)" stroke-width="3.4" stroke-linecap="round"/>
  <path d="M96 258 C132 256 160 170 208 122 C242 86 276 160 318 170 C356 180 386 118 430 108 C466 100 514 214 570 224" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-dasharray="9 7"/>
  <text x="232" y="118" text-anchor="middle" class="lbl" style="fill:var(--accent)">SN2 transition state</text>
  <text x="208" y="76" text-anchor="middle" class="lbl">SN1 first barrier</text>
  <text x="430" y="88" text-anchor="middle" class="lbl">SN1 second barrier</text>
  <text x="320" y="190" text-anchor="middle" class="note">carbocation</text>
  <text x="96" y="232" class="lbl-s">reactants</text>
  <text x="570" y="258" text-anchor="end" class="lbl-s">products</text>
  <text x="30" y="170" text-anchor="middle" class="lbl" transform="rotate(-90 30 170)">energy →</text>
  <text x="336" y="318" text-anchor="middle" class="lbl">reaction coordinate →</text>
  <g transform="translate(380 18)">
    <rect x="0" y="0" width="196" height="58" rx="10" class="paper"/>
    <line x1="14" y1="20" x2="44" y2="20" stroke="var(--accent)" stroke-width="3.4" stroke-linecap="round"/>
    <text x="54" y="25" class="lbl-s">SN2</text>
    <line x1="14" y1="42" x2="44" y2="42" stroke="currentColor" stroke-width="3" stroke-dasharray="8 6" stroke-linecap="round"/>
    <text x="54" y="47" class="lbl-s">SN1</text>
  </g>
</svg>'''},
                {"t": "formula", "tex": r"\text{rate}_{\mathrm{SN2}} = k[\ce{RX}][\ce{Nu^-}] \qquad \text{rate}_{\mathrm{SN1}} = k[\ce{RX}]", "note": r"SN2 is second order — both the haloalkane and the nucleophile appear. SN1 is first order: only the slow ionisation of the haloalkane matters, so adding more nucleophile does not speed it up."},
                {"t": "table", "head": ["Feature", "SN2", "SN1"], "rows": [
                    ["Mechanism", "One concerted step; Nu attacks as X leaves", "Two steps; carbocation intermediate"],
                    ["Rate law", r"$k[\ce{RX}][\ce{Nu^-}]$", r"$k[\ce{RX}]$"],
                    ["Stereochemistry", "Inversion (Walden)", "Racemisation"],
                    ["Best substrate", r"$\ce{CH3 > 1^\circ > 2^\circ > 3^\circ}$", r"$3^\circ > 2^\circ > 1^\circ > \ce{CH3}$"],
                    ["Solvent", "Polar aprotic (acetone, DMSO)", "Polar protic (water, ethanol)"],
                    ["Nucleophile", "Strong and in high concentration", "Weak is enough"],
                    ["Rearrangement", "Not observed", "Possible via hydride or alkyl shift"],
                ], "cap": "Benzylic and allylic halides are fast by both routes: the carbocation is resonance-stabilised (SN1) and the transition state is also stabilised (SN2). Bridgehead halides are slow by both, because backside attack is blocked and the carbocation cannot flatten."},
                {"t": "p", "h": r"Four factors decide the route. <b>Substrate:</b> methyl and primary halides prefer SN2; tertiary halides cannot be approached from behind and prefer SN1; secondary sit in between. <b>Nucleophile:</b> a strong, concentrated nucleophile (like $\ce{CN-}$ or $\ce{I-}$) pushes SN2. <b>Solvent:</b> polar aprotic solvents leave the nucleophile naked and aggressive; polar protic solvents stabilise the carbocation and favour SN1. <b>Leaving group:</b> the better the leaving group ($\ce{I- > Br- > Cl-}$), the faster both reactions."},
                {"t": "p", "h": r"Not every collision gives substitution. A strong base can instead remove a hydrogen from the carbon <b>adjacent</b> to the C–X bond — the β-carbon — and the electrons collapse to form a C=C bond. This is <b>β-elimination</b>, and with alcoholic KOH it competes strongly with substitution, especially for secondary and tertiary halides. When two alkenes are possible, <b>Saytzeff’s rule</b> says the more substituted, more stable alkene is the major product."},
                {"t": "ex", "title": "One substrate, two reagents, two products", "q": r"2-Bromobutane is treated separately with (a) aqueous KOH and (b) alcoholic KOH. Predict the major organic product in each case, name the type of reaction, and explain the difference.", "steps": [
                    {"h": r"<b>(a) Aqueous KOH.</b> Water is a polar protic solvent and $\ce{OH-}$ is a nucleophile. Substitution dominates: $\ce{CH3CH2CH(Br)CH3 + OH- -> CH3CH2CH(OH)CH3 + Br-}$. The product is <b>butan-2-ol</b>. Because the substrate is secondary, the reaction is a mixture of SN1 and SN2; the SN1 component gives partial racemisation."},
                    {"h": r"<b>(b) Alcoholic KOH.</b> In ethanol, $\ce{OH-}$ behaves as a strong base and the solvent favours elimination. A β-hydrogen is removed from C3 and the C–Br bond breaks: $\ce{CH3CH2CH(Br)CH3 + KOH(alc) ->[\Delta] CH3CH=CHCH3 + KBr + H2O}$."},
                    {"h": r"<b>Which alkene?</b> Removing H from C1 would give but-1-ene; removing H from C3 gives but-2-ene. But-2-ene is more substituted and more stable, so it is the major product (Saytzeff’s rule). But-1-ene is the minor product."},
                ], "ans": r"(a) Butan-2-ol, mainly substitution (SN1/SN2). (b) But-2-ene as the major product, with a little but-1-ene, by β-elimination."},
                {"t": "p", "h": r"Haloalkanes also react with metals. With magnesium in dry ether they form <b>Grignard reagents</b>, $\ce{R-MgX}$, in which carbon is nucleophilic — a rare and useful inversion of the usual polarity. Grignard reagents react with water to give the alkane, with formaldehyde to give a primary alcohol, with other aldehydes to give secondary alcohols, with ketones to give tertiary alcohols, and with $\ce{CO2}$ followed by acid to give a carboxylic acid. Sodium in dry ether couples two alkyl halides in the <b>Wurtz reaction</b>, best with primary halides. Reduction with $\ce{H2/Pd}$ or Zn/HCl replaces the halogen by hydrogen."},
                {"t": "check", "q": "Arrange the following in order of <em>increasing</em> rate of SN1 hydrolysis: 1-bromobutane, 2-bromobutane, 2-bromo-2-methylpropane.", "opts": ["1-bromobutane < 2-bromobutane < 2-bromo-2-methylpropane", "2-bromo-2-methylpropane < 2-bromobutane < 1-bromobutane", "2-bromobutane < 1-bromobutane < 2-bromo-2-methylpropane", "all three react at the same rate"], "ans": 0, "why": r"SN1 rate follows carbocation stability: $3^\circ > 2^\circ > 1^\circ$. The tertiary bromide gives the most stable carbocation, so it ionises fastest; the primary bromide is slowest."},
            ],
        },
        {
            "id": "haloarenes",
            "kicker": "6.4",
            "title": "Haloarenes: the bond that will not break",
            "blocks": [
                {"t": "lead", "h": r"In chlorobenzene the chlorine is attached to an $sp^2$ carbon of the ring. The C–Cl bond is shorter than in chloromethane — about 1.69 Å against 1.77 Å — and correspondingly stronger. That single change of hybridisation, plus the ring’s π system, makes the halogen remarkably reluctant to leave."},
                {"t": "list", "items": [
                    r"<b>The carbon is $sp^2$.</b> An $sp^2$ orbital has more $s$-character than an $sp^3$ orbital, so it holds the bonding electrons more tightly and the C–X bond is shorter and stronger.",
                    r"<b>The ring donates and withdraws.</b> The halogen’s lone pair can be delocalised into the ring, giving the C–X bond <b>partial double-bond character</b>. At the same time the halogen’s inductive effect withdraws electron density. The net result is a stronger, stiffer bond.",
                    r"<b>The phenyl cation is too unstable.</b> SN1 would require loss of $\ce{X-}$ to give a phenyl cation with an empty $sp^2$ orbital in the ring plane — a high-energy species. SN2 is blocked as well, because the ring prevents backside attack.",
                ]},
                {"t": "fig", "cap": r"Two reasons why the aryl C–X bond resists substitution. Left: the halogen’s lone pair is delocalised into the ring, so the C–X bond has partial double-bond character and the ortho/para positions become electron-rich. Right: losing the halogen would leave a phenyl cation with an empty $sp^2$ orbital — far too unstable to form under ordinary conditions.", "svg": r'''<svg class="fg" viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Delocalisation in chlorobenzene and the unstable phenyl cation">
  <defs>
    <marker id="c06-arr2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0 0 L10 5 L0 10 z" fill="var(--accent)"/>
    </marker>
  </defs>
  <rect x="24" y="42" width="272" height="258" rx="16" class="paper"/>
  <rect x="344" y="42" width="272" height="258" rx="16" class="paper"/>
  <text x="160" y="30" text-anchor="middle" class="lbl-s">chlorobenzene: lone pair delocalised</text>
  <text x="480" y="30" text-anchor="middle" class="lbl-s">phenyl cation: empty p orbital</text>
  <!-- left ring -->
  <path d="M160 92 L207 119 L207 173 L160 200 L113 173 L113 119 Z" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linejoin="round"/>
  <circle cx="160" cy="146" r="28" fill="none" stroke="currentColor" stroke-width="1.8" stroke-dasharray="4 4"/>
  <line x1="160" y1="92" x2="160" y2="70" class="line"/>
  <text x="160" y="58" text-anchor="middle" class="lbl">Cl</text>
  <path d="M172 72 C196 82 200 98 196 110" class="acc" marker-end="url(#c06-arr2)"/>
  <text x="226" y="96" class="note">lone pair</text>
  <text x="226" y="112" class="note">into ring</text>
  <text x="213" y="130" class="lbl-s" style="fill:var(--accent)">δ−</text>
  <text x="104" y="130" text-anchor="end" class="lbl-s" style="fill:var(--accent)">δ−</text>
  <text x="160" y="224" text-anchor="middle" class="lbl-s" style="fill:var(--accent)">δ−</text>
  <text x="160" y="250" text-anchor="middle" class="note">C–Cl has partial double-bond character</text>
  <!-- right ring -->
  <path d="M480 92 L527 119 L527 173 L480 200 L433 173 L433 119 Z" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linejoin="round"/>
  <path d="M480 92 L480 70" class="dash"/>
  <text x="480" y="124" text-anchor="middle" class="big" style="fill:var(--accent)">+</text>
  <path d="M466 76 C454 60 458 44 472 36 C486 30 496 42 490 56 Z" fill="none" stroke="var(--accent)" stroke-width="2" opacity="0.8"/>
  <path d="M494 76 C506 60 502 44 488 36 C474 30 464 42 470 56 Z" fill="none" stroke="var(--accent)" stroke-width="2" opacity="0.8"/>
  <text x="480" y="24" text-anchor="middle" class="note">empty p orbital</text>
  <text x="480" y="250" text-anchor="middle" class="note">high energy — never forms easily</text>
</svg>'''},
                {"t": "p", "h": r"Yet haloarenes are not completely inert. Under severe conditions the halogen can be replaced. The classic example is <b>Dow’s process</b>: chlorobenzene with aqueous NaOH at 623 K and 300 atm gives sodium phenoxide, $\ce{C6H5Cl + NaOH ->[623 K, 300 atm] C6H5ONa + NaCl}$, which is acidified to phenol, $\ce{C6H5ONa + H+ -> C6H5OH + Na+}$. With ammonia and a copper(I) oxide catalyst at about 473 K, chlorobenzene gives aniline. These reactions need high temperature, high pressure or a catalyst — a sharp contrast with the mild hydrolysis of a haloalkane."},
                {"t": "table", "head": ["Property", "Haloalkane", "Haloarene"], "rows": [
                    ["C–X bond", "Longer, weaker, $sp^3$ carbon", "Shorter, stronger, partial double bond"],
                    ["Nucleophilic substitution", "Easy, mild conditions", "Very difficult; needs harsh conditions"],
                    ["Hydrolysis with aqueous KOH", "Gives an alcohol", r"Only at 623 K / 300 atm (Dow)"],
                    ["SN1 / SN2", "Both available", "Neither is easy"],
                    ["Electrophilic substitution", "Not typical", "Yes; halogen is o/p directing"],
                    ["Reaction with AgNO3 (ethanol)", "Silver halide precipitates", "No precipitate at room temperature"],
                ], "cap": "The same halogen, two different worlds. Read the table as a list of contrasts, not exceptions: every difference traces back to the $sp^2$ carbon and the aromatic ring."},
                {"t": "p", "h": r"On the ring, however, the halogen is useful. It directs incoming electrophiles to the <b>ortho</b> and <b>para</b> positions. Chlorobenzene with $\ce{Cl2/FeCl3}$ gives a mixture of 1,2- and 1,4-dichlorobenzene; with concentrated $\ce{HNO3/H2SO4}$ it gives o- and p-nitrochlorobenzene; with concentrated $\ce{H2SO4}$ it gives o- and p-chlorobenzenesulphonic acid. The ring is <em>deactivated</em> overall — the halogen’s inductive withdrawal makes it less reactive than benzene — but the resonance donation stabilises the ortho/para arenium ions more than the meta one, so those positions win."},
                {"t": "p", "h": r"The explanation is a competition between two effects. The <b>−I effect</b> of chlorine pulls electron density out of the ring, making it less nucleophilic than benzene — hence deactivation. The <b>+M effect</b> donates a lone pair into the ring, and this donation stabilises the positive charge in the arenium intermediate when attack occurs at ortho or para. The +M effect does not operate at the meta position, so meta products are minor. Fluorine is the weakest +M donor but the strongest −I withdrawer; it is still o/p directing, though it deactivates the ring most strongly."},
                {"t": "ex", "title": "Distinguishing chlorobenzene from benzyl chloride", "q": r"You are given two colourless liquids, chlorobenzene and benzyl chloride ($\ce{C6H5CH2Cl}$). Describe two chemical tests that distinguish them, and explain the difference in reactivity.", "steps": [
                    {"h": r"<b>Test 1 — aqueous KOH, then acidify and test the product.</b> Benzyl chloride hydrolyses readily on warming with aqueous KOH to benzyl alcohol; chlorobenzene does not react under these conditions. Add dilute $\ce{HNO3}$ and $\ce{AgNO3}$: benzyl chloride gives a white precipitate of AgCl (after hydrolysis), chlorobenzene gives none."},
                    {"h": r"<b>Test 2 — rate of hydrolysis.</b> Benzyl chloride reacts much faster because the benzylic carbocation is resonance-stabilised by the ring (SN1), and the benzylic carbon is also open to SN2. In chlorobenzene the C–Cl bond is on an $sp^2$ ring carbon, with partial double-bond character and no accessible backside."},
                    {"h": r"<b>Conclusion.</b> The halogen in benzyl chloride is on a $sp^3$ carbon next to the ring; in chlorobenzene it is directly on the ring. Only the first is a reactive haloalkane-like C–X bond."},
                ], "ans": r"Benzyl chloride hydrolyses with aqueous KOH and gives a white AgCl precipitate with $\ce{AgNO3}$; chlorobenzene does neither under mild conditions. The benzylic C–Cl bond is $sp^3$ and activated by the ring, while the aryl C–Cl bond is $sp^2$, short and strong."},
                {"t": "recall", "q": "Why is chlorobenzene less reactive than ethyl chloride towards nucleophilic substitution, even though chlorine is more electronegative than carbon in both?", "a": r"In chlorobenzene the chlorine is on an $sp^2$ carbon; the bond is shorter and stronger, the lone pair gives it partial double-bond character, and both SN1 (unstable phenyl cation) and SN2 (blocked backside) are disfavoured. In ethyl chloride the C–Cl bond is a normal $sp^3$ bond and $\ce{Cl-}$ is a reasonable leaving group."},
            ],
        },
        {
            "id": "polyhalogen-and-environment",
            "kicker": "6.5",
            "title": "Polyhalogen compounds and the ozone hole",
            "blocks": [
                {"t": "p", "h": r"Some of the most familiar polyhalogen compounds are also the most cautionary. <b>Chloroform</b> ($\ce{CHCl3}$) is a sweet-smelling, volatile liquid once used as an anaesthetic. It is prepared by heating ethanol or acetone with bleaching powder, whose effective reagent is chlorine in alkali."},
                {"t": "p", "h": r"Chloroform is oxidised slowly by air in the presence of light to <b>phosgene</b> ($\ce{COCl2}$), a far more toxic gas: $\ce{2CHCl3 + O2 ->[light] 2COCl2 + 2HCl}$. For this reason it is stored in dark-coloured bottles, filled to the brim to exclude air, with a little ethanol added. Ethanol converts any phosgene that does form into harmless diethyl carbonate."},
                {"t": "p", "h": r"<b>Iodoform</b> ($\ce{CHI3}$) is a yellow solid with a characteristic smell. It is prepared by warming ethanol or acetone with iodine and sodium hydroxide — the <b>haloform reaction</b>. The same reaction is the basis of the <b>iodoform test</b>: compounds containing a $\ce{CH3CO-}$ group, or a $\ce{CH3CH(OH)-}$ group that can be oxidised to one, give a yellow precipitate of $\ce{CHI3}$ with iodine and alkali. Ethanol and propan-2-ol are positive; methanol and propan-1-ol are not."},
                {"t": "formula", "tex": r"\ce{CH3COCH3 + 3I2 + 4NaOH -> CHI3 + CH3COONa + 3NaI + 3H2O}", "note": r"The iodoform reaction. Iodine and alkali first convert every methyl hydrogen of the methyl ketone into iodine; the resulting $\ce{CI3}$ group is then displaced by $\ce{OH-}$, giving yellow $\ce{CHI3}$ and a carboxylate salt."},
                {"t": "p", "h": r"<b>DDT</b> — p,p′-dichlorodiphenyltrichloroethane — was the first modern insecticide and saved millions of lives by killing the mosquitoes that carry malaria. It is made from chlorobenzene and trichloroacetaldehyde (chloral) in concentrated sulphuric acid. Its problem is persistence: it is fat-soluble, does not break down quickly, and accumulates in the food chain — <b>biomagnification</b>. It is now banned or severely restricted in most countries."},
                {"t": "p", "h": r"The <b>freons</b> are chlorofluorocarbons such as $\ce{CCl2F2}$ (CFC-12) and $\ce{CCl3F}$ (CFC-11). They are non-toxic, non-flammable and chemically inert, which made them ideal refrigerants and propellants — and which also let them drift unchanged into the stratosphere. There, ultraviolet light breaks the C–Cl bond and releases chlorine atoms. A chlorine atom catalyses the destruction of ozone: $\ce{Cl^. + O3 -> ClO^. + O2}$, then $\ce{ClO^. + O^. -> Cl^. + O2}$. One chlorine atom can destroy thousands of ozone molecules before it is removed, thinning the ozone layer that shields life from ultraviolet radiation."},
                {"t": "fig", "cap": r"The catalytic cycle that destroys ozone. Ultraviolet light releases a chlorine atom from a CFC; the chlorine atom converts ozone to oxygen and is regenerated, so it can repeat the cycle many thousands of times.", "svg": r'''<svg class="fg" viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Catalytic cycle of ozone destruction by chlorine radicals">
  <defs>
    <marker id="c06-arr3" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0 0 L10 5 L0 10 z" fill="var(--accent)"/>
    </marker>
  </defs>
  <rect x="40" y="46" width="250" height="80" rx="14" class="soft"/>
  <text x="165" y="78" text-anchor="middle" class="lbl">CFC + UV light</text>
  <text x="165" y="102" text-anchor="middle" class="note">releases a chlorine atom</text>
  <rect x="350" y="46" width="250" height="80" rx="14" class="accfill"/>
  <text x="475" y="78" text-anchor="middle" class="lbl" style="fill:var(--accent)">Cl•</text>
  <text x="475" y="102" text-anchor="middle" class="note">the catalyst</text>
  <rect x="350" y="196" width="250" height="80" rx="14" class="paper"/>
  <text x="475" y="228" text-anchor="middle" class="lbl">ClO• + O₂</text>
  <text x="475" y="252" text-anchor="middle" class="note">formed with O₃</text>
  <rect x="40" y="196" width="250" height="80" rx="14" class="paper"/>
  <text x="165" y="228" text-anchor="middle" class="lbl">O₃ + UV → O₂ + O•</text>
  <text x="165" y="252" text-anchor="middle" class="note">source of the oxygen atom</text>
  <path d="M290 86 H344" class="acc" marker-end="url(#c06-arr3)"/>
  <!-- B to C: Cl. + O3 -->
  <path d="M545 126 V190" class="acc" marker-end="url(#c06-arr3)"/>
  <text x="558" y="162" class="note">+ O₃ →</text>
  <!-- C to B: ClO. + O. -->
  <path d="M455 196 V132" class="acc" marker-end="url(#c06-arr3)"/>
  <text x="445" y="160" text-anchor="end" class="note">+ O• →</text>
  <text x="445" y="176" text-anchor="end" class="note">Cl• returns</text>
  <text x="320" y="310" text-anchor="middle" class="note">One chlorine atom repeats this cycle many thousands of times.</text>
</svg>'''},
                {"t": "p", "h": r"<b>Carbon tetrachloride</b> ($\ce{CCl4}$) is another polyhalogen compound: a dense, non-polar liquid once used as a dry-cleaning solvent and in fire extinguishers. It is now avoided because it is toxic to the liver and kidneys and contributes to ozone depletion. The lesson of this section is not that halogens are bad; it is that an unreactive molecule can travel a long way before it finally reacts."},
                {"t": "check", "q": "Which compound does <em>not</em> give a yellow precipitate when warmed with iodine and sodium hydroxide?", "opts": ["Ethanol", "Propan-2-ol", "Acetone", "Propan-1-ol"], "ans": 3, "why": r"The iodoform test needs a $\ce{CH3CO-}$ group or a $\ce{CH3CH(OH)-}$ group. Propan-1-ol has neither, so it gives no $\ce{CHI3}$. Ethanol is oxidised to ethanal (a $\ce{CH3CHO}$ derivative), propan-2-ol to acetone, and acetone itself is a methyl ketone."},
                {"t": "warn", "title": "Never store chloroform in a clear bottle", "h": r"Light and air convert $\ce{CHCl3}$ to phosgene, $\ce{COCl2}$, which is far more poisonous than chloroform itself. Keep it in a dark bottle filled to the top, and add about 1% ethanol to destroy any phosgene that forms."},
            ],
        },
    ],
    "recap": [
        {"term": "C–X bond", "text": r"Polar with $\delta+$ on carbon, so nucleophiles attack. Strength $\ce{C-F > C-Cl > C-Br > C-I}$; reactivity of halides is the reverse."},
        {"term": "Naming", "text": "Halogen as prefix, lowest locant, alphabetical order. Common names: isopropyl bromide = 2-bromopropane; tert-butyl bromide = 2-bromo-2-methylpropane."},
        {"term": "SN2", "text": r"One step, backside attack, inversion, rate $= k[\ce{RX}][\ce{Nu^-}]$; favoured by methyl and $1^\circ$ substrates and polar aprotic solvents."},
        {"term": "SN1", "text": r"Two steps via a carbocation, racemisation, rate $= k[\ce{RX}]$; favoured by $3^\circ$ and benzylic/allylic substrates and polar protic solvents."},
        {"term": "Elimination", "text": r"Alcoholic KOH removes a β-H and gives an alkene; Saytzeff’s rule says the more substituted alkene is major."},
        {"term": "Haloarenes", "text": r"Aryl C–X is short and strong ($sp^2$, partial double bond); nucleophilic substitution needs harsh conditions, but the ring undergoes o/p-directed electrophilic substitution."},
    ],
    "bank": {
        "mcq": [
            {"q": "Which of the following undergoes SN1 hydrolysis fastest?", "opts": ["1-chlorobutane", "2-chlorobutane", "2-chloro-2-methylpropane", "chlorobenzene"], "ans": 2, "why": r"SN1 rate follows carbocation stability. 2-Chloro-2-methylpropane gives a tertiary carbocation, the most stable of the four. Chlorobenzene does not ionise to a phenyl cation under these conditions."},
            {"q": "The correct order of carbon–halogen bond strength is:", "opts": [r"$\ce{C-I > C-Br > C-Cl > C-F}$", r"$\ce{C-F > C-Cl > C-Br > C-I}$", r"$\ce{C-Cl > C-F > C-Br > C-I}$", r"$\ce{C-Br > C-I > C-Cl > C-F}$"], "ans": 1, "why": r"Bond strength decreases down the group as the halogen orbitals become larger and overlap less effectively with carbon’s $2p$ orbital. C–F is the strongest; C–I the weakest."},
            {"q": "Chlorobenzene is much less reactive than ethyl chloride towards nucleophilic substitution because:", "opts": ["chlorine is less electronegative than carbon", "the C–Cl bond in chlorobenzene is longer and weaker", "chlorobenzene is non-polar and cannot mix with water", "the aryl C–Cl bond has partial double-bond character and the phenyl cation is unstable"], "ans": 3, "why": r"The $sp^2$ carbon, resonance donation from chlorine and the high energy of a phenyl cation all make both SN1 and SN2 difficult. The bond is shorter and stronger, not longer and weaker."},
            {"q": "The major product when 2-bromobutane is heated with alcoholic KOH is:", "opts": ["but-1-ene", "butan-2-ol", "but-2-ene", "butane"], "ans": 2, "why": r"Alcoholic KOH promotes β-elimination. Removal of a hydrogen from C3 gives but-2-ene, the more substituted and more stable alkene (Saytzeff’s rule). Aqueous KOH would give butan-2-ol instead."},
            {"q": "The Finkelstein reaction converts an alkyl chloride or bromide into the iodide using:", "opts": ["NaI in dry acetone", "AgF in water", "Cl2 in ultraviolet light", "CuCl in concentrated HCl"], "ans": 0, "why": r"NaI in dry acetone is the Finkelstein reagent. NaI dissolves, but NaCl and NaBr do not, so they precipitate and the equilibrium shifts towards the alkyl iodide. AgF is used in the Swarts reaction; CuCl/HCl is a Sandmeyer reagent."},
        ],
        "ar": [
            {"assertion": "Chloroform is stored in dark-coloured bottles filled to the brim.", "reason": "In the presence of air and light, chloroform is slowly oxidised to phosgene, which is highly toxic.", "ans": 0, "why": r"Both statements are true, and the reason explains the precaution. Filling the bottle excludes air; the dark glass excludes light; a little ethanol destroys any phosgene formed."},
            {"assertion": "Chlorobenzene does not undergo nucleophilic substitution with aqueous hydroxide under mild conditions.", "reason": "The phenyl cation formed during the reaction is stabilised by resonance.", "ans": 2, "why": r"The assertion is true, but the reason is false. A phenyl cation is <em>not</em> resonance-stabilised — it has an empty $sp^2$ orbital in the ring plane and is very unstable. The aryl C–Cl bond is also strong and backside attack is blocked."},
        ],
        "vsa": [
            {"q": "Why is the C–Cl bond in chlorobenzene shorter and stronger than the C–Cl bond in chloromethane?", "a": r"In chlorobenzene the carbon is $sp^2$ hybridised, with more $s$-character than the $sp^3$ carbon of chloromethane, so it holds the bonding electrons more tightly. In addition, the chlorine lone pair is delocalised into the ring, giving the C–Cl bond partial double-bond character. Both effects shorten and strengthen the bond."},
            {"q": "Why is thionyl chloride preferred over phosphorus pentachloride for converting an alcohol into an alkyl chloride?", "a": r"$\ce{SOCl2}$ gives $\ce{SO2}$ and HCl as by-products, and both are gases that escape from the reaction mixture. The alkyl chloride is left behind and is easy to purify. $\ce{PCl5}$ gives liquid $\ce{POCl3}$, which contaminates the product and needs extra washing."},
            {"q": "What is a racemic mixture? Why is it optically inactive?", "a": r"A racemic mixture contains equal amounts of two enantiomers. The two rotate plane-polarised light by equal amounts in opposite directions, so the rotations cancel exactly and the mixture as a whole is optically inactive."},
        ],
        "sa": [
            {"q": "Distinguish between SN1 and SN2 mechanisms with respect to rate law, stereochemistry and the type of substrate favoured.", "a": r"<b>SN1:</b> two steps via a carbocation; rate $= k[\ce{RX}]$; the product is racemic because the planar carbocation is attacked from both faces; favoured by tertiary and benzylic/allylic substrates in polar protic solvents. <b>SN2:</b> one concerted step with backside attack; rate $= k[\ce{RX}][\ce{Nu^-}]$; the product has inverted configuration (Walden inversion); favoured by methyl and primary substrates with strong nucleophiles in polar aprotic solvents."},
            {"q": "Explain why haloalkanes are more reactive than haloarenes towards nucleophilic substitution.", "a": r"In a haloalkane the halogen sits on an $sp^3$ carbon; the C–X bond is a normal single bond, the carbon is open to backside attack, and the halide is a reasonable leaving group. In a haloarene the halogen is on an $sp^2$ ring carbon: the bond is shorter and stronger, the chlorine lone pair gives it partial double-bond character, the ring blocks backside attack, and SN1 would require an unstable phenyl cation. Haloarenes therefore need high temperature and pressure or a catalyst."},
            {"q": r"Predict the major organic product when (i) 2-bromopropane is heated with aqueous KOH, (ii) 2-bromopropane is heated with alcoholic KOH, and (iii) chlorobenzene is heated with aqueous NaOH at 623 K and 300 atm followed by acidification.", "a": r"(i) Propan-2-ol, by substitution. (ii) Propene, by β-elimination; the same alkene is the only possible product. (iii) Phenol: chlorobenzene gives sodium phenoxide under Dow’s conditions, and acidification liberates phenol."},
        ],
        "la": [
            {"q": "Describe the SN1 mechanism for the hydrolysis of 2-bromo-2-methylpropane. Include the rate law, the structure of the intermediate, and an explanation of why a racemic mixture would be obtained if the substrate were chiral.", "a": r"In SN1 the C–Br bond ionises slowly and heterolytically, releasing $\ce{Br-}$ and leaving a planar $sp^2$ carbocation, $\ce{(CH3)3C+}$. This ionisation is the rate-determining step, so rate $= k[\ce{RX}]$; the concentration of water does not appear. Water then attacks the empty $p$ orbital and loses a proton to give 2-methylpropan-2-ol. If the carbocation were chiral, attack could occur from either face with equal probability, giving the two enantiomers in equal amounts — a racemic mixture. In this particular case the carbocation has three identical methyl groups, so the product is achiral."},
            {"q": r"Starting from benzene, how would you prepare (a) chlorobenzene, (b) p-nitrochlorobenzene and (c) phenol? Give equations and conditions.", "a": r"(a) Benzene with $\ce{Cl2}$ and anhydrous $\ce{FeCl3}$ gives chlorobenzene: $\ce{C6H6 + Cl2 ->[FeCl3] C6H5Cl + HCl}$. (b) Chlorobenzene with a mixture of concentrated $\ce{HNO3}$ and concentrated $\ce{H2SO4}$ gives mainly o- and p-nitrochlorobenzene; the para isomer can be separated by crystallisation: $\ce{C6H5Cl + HNO3 ->[H2SO4] p-ClC6H4NO2 + H2O}$. (c) Chlorobenzene with aqueous NaOH at 623 K and 300 atm gives sodium phenoxide, which is acidified to phenol (Dow’s process). Alternatively, benzene sulphonic acid can be fused with NaOH and acidified, or benzenediazonium chloride can be warmed with water."},
        ],
        "cb": [
            {"title": "Two test tubes, one halogen", "intro": r"A student has two colourless liquids: 1-bromobutane and chlorobenzene. She adds ethanolic $\ce{AgNO3}$ to a little of each and warms gently. One tube gives a pale yellow precipitate; the other gives no precipitate even after several minutes.", "parts": [
                {"q": "Which tube gives the precipitate, and what is the precipitate?", "a": r"1-Bromobutane gives the precipitate. It hydrolyses to butan-1-ol and $\ce{Br-}$, which reacts with $\ce{Ag+}$ to give pale yellow silver bromide, $\ce{AgBr}$. Chlorobenzene does not hydrolyse under these mild conditions, so no $\ce{AgCl}$ forms.", "m": 1},
                {"q": "Explain, in terms of the C–X bond, why the two compounds behave so differently.", "a": r"In 1-bromobutane the C–Br bond is an $sp^3$ single bond; $\ce{Br-}$ is a good leaving group, so nucleophilic substitution is easy. In chlorobenzene the chlorine is attached to an $sp^2$ ring carbon. The bond is shorter and stronger, the chlorine lone pair gives it partial double-bond character, backside attack is blocked by the ring, and SN1 would require an unstable phenyl cation. The aryl C–Cl bond therefore resists hydrolysis.", "m": 2},
                {"q": "Write the equation for the reaction that does occur, and name the organic product.", "a": r"$\ce{CH3CH2CH2CH2Br + H2O ->[\ce{AgNO3}] CH3CH2CH2CH2OH + HBr}$ (the HBr is removed as AgBr). The organic product is butan-1-ol.", "m": 2},
            ]},
        ],
    },
}


from content.chapters.deep.c06 import EXTRA as _AUTO_EXTRA

CHAPTER["sections"].extend(_AUTO_EXTRA)
