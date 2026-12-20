CHAPTER = {
    "slug": "coordination-compounds",
    "number": 5,
    "unit_label": "Unit V",
    "title": "Coordination Compounds",
    "marks": 7,
    "minutes": 16,
    "accent": "#b5179e",
    "tagline": "Why a drop of ammonia turns copper sulphate royal blue, why a leaf is green and why a platinum complex kills cancer cells.",
    "emblem": r'''
<svg viewBox="0 0 240 240" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="A central metal ion surrounded by six ligands">
  <circle cx="120" cy="120" r="104" fill="rgba(255,255,255,0.10)" stroke="rgba(255,255,255,0.55)" stroke-width="2" stroke-dasharray="4 8"/>
  <g stroke="#fff" stroke-width="3" stroke-linecap="round">
    <line x1="120" y1="93" x2="120" y2="60"/>
    <line x1="147" y1="107" x2="175" y2="90"/>
    <line x1="147" y1="133" x2="175" y2="150"/>
    <line x1="120" y1="147" x2="120" y2="180"/>
    <line x1="93" y1="133" x2="65" y2="150"/>
    <line x1="93" y1="107" x2="65" y2="90"/>
  </g>
  <g fill="#fff" stroke="rgba(15,27,45,0.35)" stroke-width="2">
    <circle cx="120" cy="46" r="15"/><circle cx="184" cy="83" r="15"/><circle cx="184" cy="157" r="15"/>
    <circle cx="120" cy="194" r="15"/><circle cx="56" cy="157" r="15"/><circle cx="56" cy="83" r="15"/>
  </g>
  <g fill="#0f1b2d" font-family="Instrument Sans, sans-serif" font-size="12" font-weight="700" text-anchor="middle">
    <text x="120" y="50">L</text><text x="184" y="87">L</text><text x="184" y="161">L</text>
    <text x="120" y="198">L</text><text x="56" y="161">L</text><text x="56" y="87">L</text>
  </g>
  <circle cx="120" cy="120" r="27" fill="#e6ff4d" stroke="rgba(15,27,45,0.4)" stroke-width="2.5"/>
  <text x="120" y="125" text-anchor="middle" font-family="Instrument Sans, sans-serif" font-size="14" font-weight="700" fill="#0f1b2d">Co³⁺</text>
  <path d="M198 34 l4 9 9 4 -9 4 -4 9 -4 -9 -9 -4 9 -4 z" fill="#e6ff4d"/>
  <path d="M38 46 l3 6 6 3 -6 3 -3 6 -3 -6 -6 -3 6 -3 z" fill="rgba(255,255,255,0.8)"/>
</svg>''',
    "hook": [
        r"Add ammonia to pale blue copper sulphate solution and at first a milky blue precipitate appears; keep adding, and it dissolves into a brilliant royal blue. Something new has formed: each $\ce{Cu^2+}$ ion has gathered four ammonia molecules around itself, every one donating a lone pair into an empty metal orbital. This is a <b>coordination complex</b>, and in 1893 Alfred Werner proposed, against fierce scepticism, that metal ions possess a second, non-ionisable kind of valence that fixes how many groups cluster around them.",
        "Coordination chemistry is not a corner of the syllabus; it is the chemistry of life. Haemoglobin carries oxygen on an iron atom held in a ring of four nitrogen atoms, chlorophyll traps light around magnesium, and vitamin B12 depends on cobalt. A simple platinum complex, cis-platin, treats cancer, while cyanide complexes leach gold from its ore. Learn to name, draw and count what sits in the coordination sphere, and the reasons for colour, magnetism and stability follow.",
    ],
    "objectives": [
        "distinguish double salts from coordination compounds and use the terms ligand, denticity, coordination number and oxidation state correctly",
        "apply IUPAC rules to name complexes from their formulae and write formulae from names",
        "explain the hybridisation, geometry and magnetic behaviour of inner- and outer-orbital complexes using valence bond theory",
        "use crystal field theory to work out d-orbital splitting, high- or low-spin filling, crystal field stabilisation energy and colour",
        "describe the stability of complexes and their importance in analysis, metallurgy, medicine, biology and catalysis",
    ],
    "sections": [
        {
            "id": "werners-idea",
            "kicker": "5.1",
            "title": "Werner’s idea and the language of complexes",
            "blocks": [
                {"t": "lead", "h": r"Alfred Werner’s insight was that a metal ion such as $\ce{Co^3+}$ or $\ce{Pt^2+}$ shows two kinds of combining power. <b>Primary valence</b> is satisfied by ordinary ions and is ionised away in solution; <b>secondary valence</b> is satisfied by groups (ligands) that stay attached, and its number is fixed for a given metal and oxidation state — six for $\ce{Co^3+}$, four for $\ce{Pt^2+}$. In modern language the primary valence corresponds to the <b>oxidation state</b>, the secondary valence to the <b>coordination number</b>, and the secondary valences point in definite directions around the metal, which is why complexes have shapes."},
                {"t": "p", "h": r"Werner’s theory explains why a <b>double salt</b> and a <b>coordination compound</b> behave differently in water. Mohr’s salt, $\ce{FeSO4.(NH4)2SO4.6H2O}$, and carnallite, $\ce{KCl.MgCl2.6H2O}$, dissolve to give all their individual ions — tests for $\ce{Fe^2+}$, $\ce{NH4+}$ and $\ce{SO4^2-}$ all succeed. A coordination compound such as $\ce{K4[Fe(CN)6]}$ keeps its complex ion $\ce{[Fe(CN)6]^4-}$ intact in solution: it gives the tests for $\ce{K+}$ and $\ce{CN-}$ but not the usual test for $\ce{Fe^2+}$. The metal and its ligands remain together as a single unit, the <b>coordination entity</b>."},
                {"t": "list", "items": [
                    r"<b>Central atom or ion:</b> the metal at the heart of the complex; it acts as a Lewis acid because it accepts electron pairs.",
                    r"<b>Ligand:</b> an ion or molecule with at least one lone pair; it acts as a Lewis base and donates the pair. The bond formed is a coordinate (dative) bond, with both electrons coming from the ligand.",
                    r"<b>Coordination sphere:</b> the metal together with its ligands, written inside square brackets. Everything outside the brackets is the <b>outer sphere</b> and exists as free counter ions.",
                    r"<b>Coordination number:</b> the number of ligand donor atoms (lone pairs) directly attached to the metal — not the number of ligands. Bidentate ligands count twice.",
                    r"<b>Oxidation state of the metal:</b> the charge left on the central atom when all ligands and outer ions are removed with their shared electron pairs.",
                    r"<b>Denticity:</b> the number of donor atoms in one ligand that bind to the metal: unidentate (1), bidentate (2), polydentate (many).",
                ]},
                {"t": "fig", "cap": r"Anatomy of a complex salt, $\ce{[Co(NH3)6]Cl3}$. Six ammonia molecules donate a lone pair each to $\ce{Co^3+}$, giving an octahedral coordination sphere with coordination number 6. The three $\ce{Cl-}$ ions lie outside the brackets as counter ions and are free in solution; they are what silver nitrate precipitates.", "svg": r'''<svg class="fg" viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Labelled diagram of the complex hexaamminecobalt(III) chloride">
  <text x="250" y="26" text-anchor="middle" class="lbl">coordination sphere: [Co(NH₃)₆]³⁺</text>
  <path d="M168 42 h-18 v216 h18" class="line"/>
  <path d="M332 42 h18 v216 h-18" class="line"/>
  <g class="thin">
    <line x1="250" y1="150" x2="250" y2="74"/>
    <line x1="250" y1="150" x2="315.8" y2="112"/>
    <line x1="250" y1="150" x2="315.8" y2="188"/>
    <line x1="250" y1="150" x2="250" y2="226"/>
    <line x1="250" y1="150" x2="184.2" y2="188"/>
    <line x1="250" y1="150" x2="184.2" y2="112"/>
  </g>
  <g fill="#fff" stroke="currentColor" stroke-width="2">
    <circle cx="250" cy="74" r="18"/><circle cx="315.8" cy="112" r="18"/><circle cx="315.8" cy="188" r="18"/>
    <circle cx="250" cy="226" r="18"/><circle cx="184.2" cy="188" r="18"/><circle cx="184.2" cy="112" r="18"/>
  </g>
  <g class="tiny" text-anchor="middle">
    <text x="250" y="78">NH₃</text><text x="315.8" y="116">NH₃</text><text x="315.8" y="192">NH₃</text>
    <text x="250" y="230">NH₃</text><text x="184.2" y="192">NH₃</text><text x="184.2" y="116">NH₃</text>
  </g>
  <circle cx="250" cy="150" r="24" class="hi"/>
  <text x="250" y="155" text-anchor="middle" class="lbl">Co³⁺</text>
  <line x1="90" y1="150" x2="224" y2="150" class="thin"/>
  <text x="16" y="146" class="lbl">central metal</text>
  <text x="16" y="164" class="lbl-s">ion: Co³⁺</text>
  <line x1="369" y1="78" x2="332" y2="103" class="thin"/>
  <text x="372" y="72" class="lbl">ligand (Lewis base)</text>
  <text x="372" y="90" class="lbl-s">NH₃ donates a lone pair</text>
  <g>
    <circle cx="398" cy="160" r="18" class="soft"/><circle cx="398" cy="206" r="18" class="soft"/><circle cx="398" cy="252" r="18" class="soft"/>
  </g>
  <g class="lbl-s" text-anchor="middle">
    <text x="398" y="164">Cl⁻</text><text x="398" y="210">Cl⁻</text><text x="398" y="256">Cl⁻</text>
  </g>
  <text x="428" y="180" class="lbl">counter ions</text>
  <text x="428" y="198" class="lbl-s">3 Cl⁻, ionisable</text>
  <line x1="250" y1="272" x2="250" y2="246" class="thin"/>
  <text x="250" y="288" text-anchor="middle" class="lbl">coordination number = 6</text>
  <text x="250" y="306" text-anchor="middle" class="note">six donor atoms, one from each NH₃</text>
</svg>'''},
                {"t": "p", "h": r"Ligands are classified by denticity. <b>Unidentate</b> ligands have one donor atom: $\ce{NH3}$, $\ce{H2O}$, $\ce{Cl-}$, $\ce{CN-}$, $\ce{OH-}$ and $\ce{CO}$. <b>Bidentate</b> ligands bind through two atoms and form a ring with the metal: oxalate ($\ce{C2O4^2-}$) through two oxygens, and ethylenediamine (en, $\ce{H2NCH2CH2NH2}$) through two nitrogens. Larger ligands such as diethylenetriamine (dien, three N) and $\ce{EDTA^4-}$ (ethylenediaminetetraacetate: two N and four O) are polydentate; $\ce{EDTA^4-}$ is <b>hexadentate</b>. When a bidentate or polydentate ligand grips the metal in this way the complex is a <b>chelate</b>, and the resulting five- or six-membered rings make it extra stable. <b>Ambidentate</b> ligands can attach through either of two different atoms: $\ce{NO2-}$ through N (nitrito-N, or nitro) or O (nitrito-O), and $\ce{SCN-}$ through S (thiocyanato-S) or N (thiocyanato-N)."},
                {"t": "table", "head": ["Ligand", "Name in a complex", "Charge", "Denticity and donor atom"], "rows": [
                    [r"$\ce{NH3}$", "ammine", "0", "1 (N)"],
                    [r"$\ce{H2O}$", "aqua", "0", "1 (O)"],
                    [r"$\ce{Cl-}$", "chlorido", "−1", "1 (Cl)"],
                    [r"$\ce{CN-}$", "cyanido", "−1", "1 (C)"],
                    [r"$\ce{CO}$", "carbonyl", "0", "1 (C)"],
                    [r"$\ce{NO2-}$", "nitrito-N / nitrito-O", "−1", "1 (N or O); ambidentate"],
                    [r"$\ce{SCN-}$", "thiocyanato-S / -N", "−1", "1 (S or N); ambidentate"],
                    [r"$\ce{OH-}$", "hydroxido", "−1", "1 (O)"],
                    [r"$\ce{C2O4^2-}$", "oxalato", "−2", "2 (O, O)"],
                    ["en", "ethylenediamine", "0", "2 (N, N)"],
                    [r"$\ce{EDTA^4-}$", "ethylenediaminetetraacetato", "−4", "6 (2 N, 4 O)"],
                ], "cap": r"Ligands you must know. The denticity tells you how many donor atoms one ligand contributes to the coordination number; the charge tells you how it affects the metal’s oxidation state."},
                {"t": "p", "h": r"Use the charges to find the oxidation state: the sum of the metal’s oxidation state and all ligand charges equals the overall charge on the complex. In $\ce{[Co(NH3)6]Cl3}$ the three chloride ions outside make the complex ion $+3$; ammonia is neutral, so cobalt is +3. In $\ce{K4[Fe(CN)6]}$ the complex ion carries charge $-4$ and six $\ce{CN-}$ contribute $-6$, so $x + 6(-1) = -4$ and iron is +2. In $\ce{[Ni(CO)4]}$ both nickel and the ligands are neutral, so nickel is 0. Complexes may be <b>cationic</b> ($\ce{[Co(NH3)6]^3+}$), <b>anionic</b> ($\ce{[Fe(CN)6]^4-}$) or <b>neutral</b> ($\ce{[Ni(CO)4]}$); <b>homoleptic</b> if all ligands are alike and <b>heteroleptic</b> if more than one kind is present, as in $\ce{[Co(NH3)4Cl2]+}$."},
                {"t": "formula", "tex": r"\text{EAN} = (Z - x) + 2n", "note": r"The effective atomic number rule: $Z$ is the atomic number of the metal, $x$ its oxidation state, $n$ the coordination number, and each donor atom contributes 2 electrons. A stable complex often reaches the electron count of the next noble gas: $\ce{[Fe(CN)6]^4-}$ gives $(26 - 2) + 12 = 36$ (Kr); $\ce{[Co(NH3)6]^3+}$ gives $(27 - 3) + 12 = 36$; $\ce{[Ni(CO)4]}$ gives $(28 - 0) + 8 = 36$. The rule is useful but not universal."},
                {"t": "check", "q": "Which of the following is a hexadentate ligand?", "opts": ["Ethylenediamine (en)", "Oxalate ion", r"$\ce{EDTA^4-}$", "Ammonia"], "ans": 2, "why": r"$\ce{EDTA^4-}$ binds through two nitrogen and four oxygen donor atoms, six in all. en and oxalate are bidentate, and ammonia is unidentate."},
            ],
        },
        {
            "id": "nomenclature-isomerism",
            "kicker": "5.2",
            "title": "Naming complexes and isomerism",
            "blocks": [
                {"t": "p", "h": r"Naming follows a fixed drill. (1) Name the cation first and the anion second, just as for ordinary salts. (2) Inside the coordination sphere, list the ligands <b>alphabetically</b> by their names, ignoring the multiplying prefixes di-, tri-, tetra- (but not bis-, tris- for complex ligand names). (3) Anionic ligands end in <b>-o</b> (chlorido, cyanido, hydroxido, oxalato, nitrito-N); neutral ligands keep their usual names, with a double m in <b>ammine</b> and <b>aqua</b> for water. (4) Give the metal’s oxidation state as Roman numerals in parentheses. (5) If the complex ion is an anion, the metal name ends in <b>-ate</b>: ferrate, cuprate, cobaltate, nickelate, platinate. (6) In polynuclear complexes a bridging ligand is marked <b>μ</b> together with the number of metal centres it joins."},
                {"t": "ex", "title": "From formula to name — and back again", "q": r"Give the IUPAC names of (a) $\ce{[Co(NH3)4Cl2]Cl}$ and (b) $\ce{[Ni(CO)4]}$; write the formula of (c) tetraammineaquachloridocobalt(III) chloride.", "steps": [
                    {"h": r"<b>(a) Ligands and charge:</b> ligands are ammine (neutral) and chlorido (−1 each). One $\ce{Cl-}$ lies outside, so the complex ion is $+1$: $x + 2(-1) = +1$, giving $x = +3$. Alphabetical order: ammine before chlorido. Name: <b>tetraamminedichloridocobalt(III) chloride</b>."},
                    {"h": r"<b>(b) Neutral complex:</b> four carbonyl ligands, Ni oxidation state 0 (the complex is neutral). Name: <b>tetracarbonylnickel(0)</b>."},
                    {"h": r"<b>(c) Building the formula:</b> ligands are four ammine and one aqua (both neutral) and one chlorido (−1). With Co(III), the complex ion has charge $+3 + (-1) = +2$, so <b>two</b> chloride counter ions are needed to make the compound neutral. Formula: $\ce{[Co(NH3)4(H2O)Cl]Cl2}$."},
                ], "ans": r"(a) tetraamminedichloridocobalt(III) chloride; (b) tetracarbonylnickel(0); (c) $\ce{[Co(NH3)4(H2O)Cl]Cl2}$."},
                {"t": "p", "h": r"<b>Isomerism</b> in complexes comes in two families. <b>Structural isomers</b> differ in which atoms are joined: <em>ionisation</em> isomers exchange a ligand inside the sphere with a counter ion outside; <em>coordination</em> isomers swap ligands between a complex cation and a complex anion; <em>hydrate</em> (solvate) isomers differ in how many water molecules are bound to the metal and how many sit as water of crystallisation; <em>linkage</em> isomers arise from ambidentate ligands such as $\ce{NO2-}$ or $\ce{SCN-}$ binding through a different atom. <b>Stereoisomers</b> have the same bonds but a different arrangement in space: geometrical isomers (cis and trans) and optical isomers (mirror images that cannot be superimposed)."},
                {"t": "table", "head": ["Isomer type", "Example pair", "How they differ"], "rows": [
                    ["Ionisation", r"$\ce{[Co(NH3)5Br]SO4}$ and $\ce{[Co(NH3)5SO4]Br}$", "One gives a white $\\ce{BaSO4}$ precipitate with $\\ce{BaCl2}$, the other a pale yellow $\\ce{AgBr}$ precipitate with $\\ce{AgNO3}$"],
                    ["Coordination", r"$\ce{[Co(NH3)6][Cr(CN)6]}$ and $\ce{[Cr(NH3)6][Co(CN)6]}$", "The ligands are exchanged between the two metal centres"],
                    ["Hydrate", r"$\ce{[Cr(H2O)6]Cl3}$ (violet), $\ce{[Cr(H2O)5Cl]Cl2.H2O}$ (grey-green), $\ce{[Cr(H2O)4Cl2]Cl.2H2O}$ (green)", "Water molecules move from inside the sphere to water of crystallisation"],
                    ["Linkage", r"$\ce{[Co(NH3)5(NO2)]^2+}$ (nitro-N, yellow-brown) and the nitrito-O isomer (red)", r"$\ce{NO2-}$ is bound through N in one, through O in the other"],
                    ["Geometrical", r"cis- and trans-$\ce{[Pt(NH3)2Cl2]}$; cis- and trans-$\ce{[Co(NH3)4Cl2]+}$", "Identical ligands are adjacent (cis) or opposite (trans)"],
                    ["Optical", r"$\ce{[Co(en)3]^3+}$ and cis-$\ce{[Co(en)2Cl2]+}$", "Non-superimposable mirror images (enantiomers)"],
                ], "cap": r"One table, all six families. Ionisation and hydrate isomers can be told apart simply by testing the ions present in solution with $\ce{AgNO3}$ or $\ce{BaCl2}$."},
                {"t": "fig", "cap": r"Geometrical isomerism in a square planar complex. In cis-$\ce{[Pt(NH3)2Cl2]}$ the two ammonia ligands sit next to each other, while in the trans isomer they lie opposite. The cis form (cis-platin) binds DNA and is an anticancer drug; the trans form is clinically inactive.", "svg": r'''<svg class="fg" viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Cis and trans isomers of square planar diamminedichloridoplatinum(II)">
  <text x="170" y="36" text-anchor="middle" class="lbl">cis-[Pt(NH₃)₂Cl₂]</text>
  <text x="470" y="36" text-anchor="middle" class="lbl">trans-[Pt(NH₃)₂Cl₂]</text>
  <g class="line">
    <line x1="170" y1="160" x2="170" y2="82"/><line x1="170" y1="160" x2="248" y2="160"/>
    <line x1="170" y1="160" x2="170" y2="238"/><line x1="170" y1="160" x2="92" y2="160"/>
    <line x1="470" y1="160" x2="470" y2="82"/><line x1="470" y1="160" x2="548" y2="160"/>
    <line x1="470" y1="160" x2="470" y2="238"/><line x1="470" y1="160" x2="392" y2="160"/>
  </g>
  <g fill="#fff" stroke="currentColor" stroke-width="2">
    <circle cx="170" cy="82" r="22"/><circle cx="248" cy="160" r="22"/><circle cx="170" cy="238" r="22"/><circle cx="92" cy="160" r="22"/>
    <circle cx="470" cy="82" r="22"/><circle cx="548" cy="160" r="22"/><circle cx="470" cy="238" r="22"/><circle cx="392" cy="160" r="22"/>
  </g>
  <g class="tiny" text-anchor="middle">
    <text x="170" y="86">NH₃</text><text x="248" y="164">NH₃</text><text x="170" y="242">Cl</text><text x="92" y="164">Cl</text>
    <text x="470" y="86">NH₃</text><text x="548" y="164">Cl</text><text x="470" y="242">NH₃</text><text x="392" y="164">Cl</text>
  </g>
  <circle cx="170" cy="160" r="24" class="hi"/>
  <circle cx="470" cy="160" r="24" class="hi"/>
  <text x="170" y="165" text-anchor="middle" class="lbl">Pt</text>
  <text x="470" y="165" text-anchor="middle" class="lbl">Pt</text>
  <text x="170" y="294" text-anchor="middle" class="lbl-s">NH₃ ligands adjacent (90° apart)</text>
  <text x="170" y="316" text-anchor="middle" class="note">cisplatin: binds DNA, used in chemotherapy</text>
  <text x="470" y="294" text-anchor="middle" class="lbl-s">NH₃ ligands opposite (180° apart)</text>
  <text x="470" y="316" text-anchor="middle" class="note">transplatin: clinically inactive</text>
</svg>'''},
                {"t": "p", "h": r"<b>Optical isomerism</b> appears when a complex and its mirror image cannot be laid on top of each other. The classic case is tris(ethylenediamine)cobalt(III), $\ce{[Co(en)3]^3+}$: the three chelate rings twist around the metal like the blades of a propeller, and the left-handed and right-handed propellers are different molecules. Such a pair is called <b>enantiomers</b>; the two forms rotate the plane of polarised light by equal amounts in opposite directions and are said to be optically active. A related pair is cis-$\ce{[Co(en)2Cl2]+}$, which has two mirror forms, whereas trans-$\ce{[Co(en)2Cl2]+}$ has a plane of symmetry and is optically inactive. Square planar complexes never show optical isomerism because all four ligands and the metal lie in one plane."},
                {"t": "fig", "cap": r"Optical isomerism in $\ce{[Co(en)3]^3+}$. The three bidentate ethylenediamine ligands wrap around the cobalt like a three-bladed propeller; the two arrangements are mirror images that cannot be superimposed, so they form an optically active pair of enantiomers.", "svg": r'''<svg class="fg" viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="A pair of mirror-image optical isomers of tris(ethylenediamine)cobalt(III)">
  <line x1="320" y1="24" x2="320" y2="292" class="dash"/>
  <text x="165" y="34" text-anchor="middle" class="lbl">Co(en)₃³⁺ — mirror image 1</text>
  <text x="475" y="34" text-anchor="middle" class="lbl">Co(en)₃³⁺ — mirror image 2</text>
  <g transform="translate(165 150)">
    <path d="M0 0 C 20 -25, 50 -27, 67 -15 C 51 -5, 25 7, 0 0 Z" class="accfill" transform="rotate(0)"/>
    <path d="M0 0 C 20 -25, 50 -27, 67 -15 C 51 -5, 25 7, 0 0 Z" class="accfill" transform="rotate(120)"/>
    <path d="M0 0 C 20 -25, 50 -27, 67 -15 C 51 -5, 25 7, 0 0 Z" class="accfill" transform="rotate(240)"/>
    <circle cx="0" cy="0" r="20" class="hi"/>
    <text x="0" y="5" text-anchor="middle" class="lbl">Co³⁺</text>
  </g>
  <g transform="translate(475 150)">
    <path d="M0 0 C -20 -25, -50 -27, -67 -15 C -51 -5, -25 7, 0 0 Z" class="accfill" transform="rotate(0)"/>
    <path d="M0 0 C -20 -25, -50 -27, -67 -15 C -51 -5, -25 7, 0 0 Z" class="accfill" transform="rotate(120)"/>
    <path d="M0 0 C -20 -25, -50 -27, -67 -15 C -51 -5, -25 7, 0 0 Z" class="accfill" transform="rotate(240)"/>
    <circle cx="0" cy="0" r="20" class="hi"/>
    <text x="0" y="5" text-anchor="middle" class="lbl">Co³⁺</text>
  </g>
  <text x="165" y="248" text-anchor="middle" class="lbl-s">enantiomer 1</text>
  <text x="475" y="248" text-anchor="middle" class="lbl-s">enantiomer 2</text>
  <text x="165" y="272" text-anchor="middle" class="note">rotates plane-polarised light</text>
  <text x="475" y="272" text-anchor="middle" class="note">rotates it equally, opposite sense</text>
  <text x="320" y="314" text-anchor="middle" class="note">Non-superimposable mirror images: an optically active pair of enantiomers.</text>
</svg>'''},
                {"t": "p", "h": r"Counting the ions a complex releases in water is a favourite exam question. Silver nitrate precipitates only the halide ions that are <em>outside</em> the coordination sphere: one mole of $\ce{[Co(NH3)6]Cl3}$ gives 3 mol of $\ce{AgCl}$, so it furnishes 4 ions per formula unit (one complex cation and three chlorides); $\ce{[Co(NH3)5Cl]Cl2}$ gives 2 mol of $\ce{AgCl}$ (3 ions); $\ce{[Co(NH3)4Cl2]Cl}$ gives 1 mol of $\ce{AgCl}$ (2 ions); and $\ce{[Co(NH3)3Cl3]}$ gives none (it is a non-electrolyte). Likewise $\ce{[Co(NH3)5SO4]Br}$ gives a precipitate only with $\ce{AgNO3}$ (for $\ce{Br-}$), not with $\ce{BaCl2}$, because the sulfate is locked inside the sphere. The electrical conductivity of solutions follows the same order."},
                {"t": "check", "q": "Which of the following complexes can exist as a pair of optically active isomers?", "opts": [r"trans-$\ce{[Co(en)2Cl2]+}$", r"cis-$\ce{[Co(en)2Cl2]+}$", r"trans-$\ce{[Pt(NH3)2Cl2]}$", r"$\ce{[Ni(CO)4]}$"], "ans": 1, "why": r"cis-$\ce{[Co(en)2Cl2]+}$ has no plane or centre of symmetry, so its mirror image cannot be superimposed. The trans isomer has a plane of symmetry, the square planar platinum complex is planar, and $\ce{[Ni(CO)4]}$ is tetrahedral with identical ligands."},
            ],
        },
        {
            "id": "valence-bond-theory",
            "kicker": "5.3",
            "title": "Bonding I: valence bond theory",
            "blocks": [
                {"t": "lead", "h": r"<b>Valence bond theory</b> treats a complex as a Lewis acid–base adduct held together by coordinate bonds. Each ligand supplies a lone pair into an empty metal orbital; the metal first hybridises a set of its empty orbitals, and the hybrid orbitals point in the geometry of the complex. How many d orbitals take part depends on whether the ligand is strong enough to pair up the metal’s unpaired d electrons. Pairing frees an inner (n−1)d orbital for hybridisation, giving an <b>inner orbital complex</b> such as $d^2sp^3$ octahedral $\ce{[Fe(CN)6]^3-}$; if no pairing occurs, the metal uses outer nd orbitals, giving an <b>outer orbital complex</b> such as $sp^3d^2$ octahedral $\ce{[FeF6]^3-}$."},
                {"t": "list", "items": [
                    r"<b>Coordination number 2:</b> $sp$ hybridisation, linear — $\ce{[Ag(NH3)2]+}$, $\ce{[Cu(CN)2]-}$.",
                    r"<b>Coordination number 3:</b> $sp^2$, trigonal planar (rare).",
                    r"<b>Coordination number 4:</b> $sp^3$ gives tetrahedral ($\ce{[Ni(CO)4]}$, $\ce{[NiCl4]^2-}$); $dsp^2$ gives square planar ($\ce{[Ni(CN)4]^2-}$, $\ce{[Pt(NH3)2Cl2]}$).",
                    r"<b>Coordination number 5:</b> $sp^3d$, trigonal bipyramidal — $\ce{[Fe(CO)5]}$.",
                    r"<b>Coordination number 6:</b> $d^2sp^3$ (inner orbital) or $sp^3d^2$ (outer orbital), octahedral — $\ce{[Fe(CN)6]^3-}$, $\ce{[CoF6]^3-}$.",
                ]},
                {"t": "table", "head": ["Complex", "Metal ion and d electrons", "Hybridisation", "Geometry", "Unpaired electrons / magnetism", "Type"], "rows": [
                    [r"$\ce{[Fe(CN)6]^3-}$", r"$\ce{Fe^3+}$, $3d^5$", r"$d^2sp^3$", "Octahedral", "1; paramagnetic (1.73 BM)", "Inner orbital"],
                    [r"$\ce{[FeF6]^3-}$", r"$\ce{Fe^3+}$, $3d^5$", r"$sp^3d^2$", "Octahedral", "5; paramagnetic (5.92 BM)", "Outer orbital"],
                    [r"$\ce{[Co(NH3)6]^3+}$", r"$\ce{Co^3+}$, $3d^6$", r"$d^2sp^3$", "Octahedral", "0; diamagnetic", "Inner orbital"],
                    [r"$\ce{[CoF6]^3-}$", r"$\ce{Co^3+}$, $3d^6$", r"$sp^3d^2$", "Octahedral", "4; paramagnetic (4.90 BM)", "Outer orbital"],
                    [r"$\ce{[Ni(CO)4]}$", r"Ni(0), $3d^{10}$", r"$sp^3$", "Tetrahedral", "0; diamagnetic", "Outer orbital"],
                    [r"$\ce{[Ni(CN)4]^2-}$", r"$\ce{Ni^2+}$, $3d^8$", r"$dsp^2$", "Square planar", "0; diamagnetic", "Inner orbital"],
                    [r"$\ce{[NiCl4]^2-}$", r"$\ce{Ni^2+}$, $3d^8$", r"$sp^3$", "Tetrahedral", "2; paramagnetic (2.83 BM)", "Outer orbital"],
                ], "cap": r"Valence bond pictures of standard complexes. Strong-field ligands such as $\ce{CN-}$ and $\ce{NH3}$ pair the d electrons and force inner-orbital hybridisation; weak-field $\ce{F-}$ and $\ce{Cl-}$ leave the d electrons unpaired and use outer d orbitals."},
                {"t": "p", "h": r"A complex with unpaired electrons is <b>paramagnetic</b>: it is attracted into a magnetic field and its magnetic moment can be measured. If all electrons are paired the complex is <b>diamagnetic</b> and is weakly repelled by a field. VBT predicts the number of unpaired electrons from the orbital filling, and the <b>spin-only formula</b> converts that number into a moment. Compare the two nickel(II) complexes: $\ce{[Ni(CN)4]^2-}$ is square planar and diamagnetic because the strong $\ce{CN-}$ ligands pair the two unpaired electrons of $3d^8$, while $\ce{[NiCl4]^2-}$ is tetrahedral and paramagnetic with two unpaired electrons. Notice also that a metal’s oxidation state matters: neutral Ni(0) in $\ce{[Ni(CO)4]}$ has a full $3d^{10}$ set and is diamagnetic."},
                {"t": "formula", "tex": r"\mu = \sqrt{n(n+2)}\ \text{BM}", "note": r"Spin-only magnetic moment from the number of unpaired electrons $n$ predicted by the bonding picture: $n = 0 \rightarrow 0$ (diamagnetic); $n = 1 \rightarrow 1.73$ BM; $n = 2 \rightarrow 2.83$ BM; $n = 3 \rightarrow 3.87$ BM; $n = 4 \rightarrow 4.90$ BM; $n = 5 \rightarrow 5.92$ BM. The measured moment is often a little larger because orbital motion also contributes."},
                {"t": "ex", "title": "Predicting geometry and magnetism with VBT", "q": r"Using valence bond theory, predict the hybridisation, geometry, number of unpaired electrons and magnetic behaviour of $\ce{[Co(NH3)6]^3+}$ and $\ce{[CoF6]^3-}$.", "steps": [
                    {"h": r"<b>Cobalt(III):</b> Co is $[\mathrm{Ar}]\,3d^7 4s^2$; removing three electrons gives $\ce{Co^3+}$ = $3d^6$, with four unpaired electrons."},
                    {"h": r"<b>With $\ce{NH3}$:</b> ammonia is a strong enough field to pair the six electrons in the three 3d orbitals not used for hybridisation. Two empty 3d orbitals combine with 4s and three 4p orbitals: $d^2sp^3$. The complex is octahedral, inner orbital, with 0 unpaired electrons — diamagnetic."},
                    {"h": r"<b>With $\ce{F-}$:</b> fluoride cannot pair the d electrons. All six electrons keep their places in the 3d orbitals (one pair and four single), and hybridisation uses the outer 4d orbitals: $sp^3d^2$. The complex is octahedral, outer orbital, with 4 unpaired electrons — paramagnetic, $\mu = \sqrt{4 \times 6} = 4.90\ \text{BM}$."},
                ], "ans": r"$\ce{[Co(NH3)6]^3+}$: $d^2sp^3$, octahedral, 0 unpaired, diamagnetic. $\ce{[CoF6]^3-}$: $sp^3d^2$, octahedral, 4 unpaired, paramagnetic (4.90 BM)."},
                {"t": "p", "h": r"Valence bond theory explains shapes and magnetism well, but it leaves important questions unanswered. It gives <b>no explanation of colour</b>: it says nothing about the d–d transitions that produce the colours of complexes. It offers no quantitative way to decide whether a ligand will pair electrons or not, so it cannot account for the <b>spectrochemical series</b> or why $\ce{CN-}$ and $\ce{CO}$ are strong field while $\ce{F-}$ and $\ce{Cl-}$ are weak. It is poor at describing π-bonding and back-bonding (essential in carbonyls), gives no account of the thermodynamic stability of complexes, and predicts magnetic moments only qualitatively. Crystal field theory, met next, repairs several of these gaps."},
                {"t": "check", "q": r"A tetrahedral, diamagnetic complex is formed by nickel in the zero oxidation state. Which formula fits?", "opts": [r"$\ce{[Ni(CN)4]^2-}$", r"$\ce{[Ni(CO)4]}$", r"$\ce{[NiCl4]^2-}$", r"$\ce{[Ni(H2O)6]^2+}$"], "ans": 1, "why": r"Ni(0) has a filled $3d^{10}$ set, so all electrons are paired and $sp^3$ hybridisation gives a tetrahedral, diamagnetic complex. $\ce{[Ni(CN)4]^2-}$ is square planar, $\ce{[NiCl4]^2-}$ has two unpaired electrons, and the nickel(II) aqua ion is $3d^8$ and paramagnetic."},
                {"t": "recall", "q": r"Why is $\ce{[Fe(CN)6]^3-}$ an inner orbital complex while $\ce{[FeF6]^3-}$ is outer orbital?", "a": r"Both contain $\ce{Fe^3+}$ ($3d^5$). $\ce{CN-}$ is a strong-field ligand and pairs the d electrons, freeing 3d orbitals for $d^2sp^3$ hybrids (inner orbital; one unpaired electron). $\ce{F-}$ is a weak-field ligand and cannot pair them, so the outer 4d orbitals are used in $sp^3d^2$ hybridisation (outer orbital; five unpaired electrons)."},
            ],
        },
        {
            "id": "crystal-field-theory",
            "kicker": "5.4",
            "title": "Bonding II: crystal field theory",
            "blocks": [
                {"t": "lead", "h": r"<b>Crystal field theory</b> begins with a simpler picture: the metal–ligand bond is purely electrostatic. Ligand lone pairs or anions are treated as point charges or dipoles that repel the metal’s d electrons. In an isolated metal ion the five d orbitals have the same energy, but an approaching set of ligands repels them unequally. In an <b>octahedral</b> field two orbitals, $d_{x^2-y^2}$ and $d_{z^2}$ (called $e_g$), point straight at the ligands and are raised by $+0.6\Delta_o$; the other three, $d_{xy}$, $d_{yz}$ and $d_{xz}$ ($t_{2g}$), lie between the ligands and are lowered by $-0.4\Delta_o$. The total separation is the crystal field splitting $\Delta_o$ (also written $10Dq$). In a <b>tetrahedral</b> field the pattern is inverted and smaller: $\Delta_t = \tfrac{4}{9}\Delta_o$, with the $e_g$ set lower and the $t_{2g}$ set higher."},
                {"t": "fig", "cap": r"Splitting of the d orbitals in an octahedral field and the two ways of filling a $d^6$ ion. If the splitting is smaller than the pairing energy ($\Delta_o < P$), the fourth and fifth electrons go singly into $e_g$: high spin, four unpaired. If $\Delta_o > P$, all six pair in $t_{2g}$: low spin, diamagnetic.", "svg": r'''<svg class="fg" viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Octahedral crystal field splitting and high-spin versus low-spin d6 electron filling">
  <text x="110" y="32" class="lbl">octahedral field splitting</text>
  <line x1="64" y1="300" x2="64" y2="52" class="line"/>
  <path d="M64 42 l-5 11 h10 z" fill="currentColor"/>
  <text x="46" y="180" text-anchor="middle" class="lbl" transform="rotate(-90 46 180)">energy →</text>
  <line x1="80" y1="170" x2="310" y2="170" class="dash"/>
  <line x1="152" y1="100" x2="204" y2="100" class="line"/>
  <line x1="238" y1="100" x2="290" y2="100" class="line"/>
  <line x1="127" y1="230" x2="173" y2="230" class="line"/>
  <line x1="192" y1="230" x2="238" y2="230" class="line"/>
  <line x1="257" y1="230" x2="303" y2="230" class="line"/>
  <text x="213" y="88" text-anchor="middle" class="lbl-s">eg</text>
  <text x="215" y="254" text-anchor="middle" class="lbl-s">t2g</text>
  <text x="74" y="84" class="lbl-s" style="fill:var(--accent)">+0.6Δo</text>
  <text x="74" y="222" class="lbl-s" style="fill:var(--accent)">−0.4Δo</text>
  <line x1="336" y1="120" x2="336" y2="210" class="line"/>
  <path d="M336 104 l-6 12 h12 z" fill="currentColor"/>
  <path d="M336 228 l-6 -12 h12 z" fill="currentColor"/>
  <text x="350" y="174" class="lbl">Δ<tspan baseline-shift="sub" font-size="70%">o</tspan></text>
  <text x="500" y="44" text-anchor="middle" class="lbl">d⁶: high spin vs low spin</text>
  <line x1="404" y1="110" x2="432" y2="110" class="line"/>
  <line x1="440" y1="110" x2="468" y2="110" class="line"/>
  <line x1="380" y1="210" x2="406" y2="210" class="line"/>
  <line x1="420" y1="210" x2="446" y2="210" class="line"/>
  <line x1="460" y1="210" x2="486" y2="210" class="line"/>
  <g class="lbl" text-anchor="middle">
    <text x="418" y="104">↑</text><text x="454" y="104">↑</text>
    <text x="393" y="204">↑↓</text><text x="433" y="204">↑</text><text x="473" y="204">↑</text>
  </g>
  <text x="420" y="238" text-anchor="middle" class="lbl">high spin</text>
  <text x="420" y="255" text-anchor="middle" class="lbl-s">4 unpaired</text>
  <text x="420" y="271" text-anchor="middle" class="lbl-s">μ = 4.90 BM</text>
  <text x="420" y="291" text-anchor="middle" class="note">weak field: Δo &lt; P</text>
  <line x1="532" y1="110" x2="560" y2="110" class="line"/>
  <line x1="568" y1="110" x2="596" y2="110" class="line"/>
  <line x1="508" y1="210" x2="534" y2="210" class="line"/>
  <line x1="548" y1="210" x2="574" y2="210" class="line"/>
  <line x1="588" y1="210" x2="614" y2="210" class="line"/>
  <g class="lbl" text-anchor="middle">
    <text x="521" y="204">↑↓</text><text x="561" y="204">↑↓</text><text x="601" y="204">↑↓</text>
  </g>
  <text x="560" y="238" text-anchor="middle" class="lbl">low spin</text>
  <text x="560" y="255" text-anchor="middle" class="lbl-s">0 unpaired</text>
  <text x="560" y="271" text-anchor="middle" class="lbl-s">diamagnetic</text>
  <text x="560" y="291" text-anchor="middle" class="note">strong field: Δo &gt; P</text>
  <text x="320" y="323" text-anchor="middle" class="note">Only d⁴–d⁷ octahedral ions have a choice: a large Δo pairs the electrons in t2g.</text>
</svg>'''},
                {"t": "formula", "tex": r"\text{CFSE} = (-0.4x + 0.6y)\,\Delta_o + n_p P", "note": r"In an octahedral field, $x$ is the number of d electrons in $t_{2g}$ and $y$ the number in $e_g$; $n_p$ is the number of <em>extra</em> electron pairs formed compared with Hund’s rule, and $P$ is the pairing energy. For $d^6$ high spin ($t_{2g}^4 e_g^2$): CFSE $= -0.4\Delta_o$. For $d^6$ low spin ($t_{2g}^6$): CFSE $= -2.4\Delta_o + 2P$. For a tetrahedral field use $\Delta_t = \tfrac{4}{9}\Delta_o$."},
                {"t": "p", "h": r"For $d^4$ to $d^7$ ions in an octahedral field, two arrangements compete. If the splitting $\Delta_o$ is larger than the <b>pairing energy</b> $P$ (the repulsion cost of putting two electrons in one orbital), the fourth electron prefers to pair in a $t_{2g}$ orbital rather than climb to $e_g$: <b>low spin</b>. If $P > \Delta_o$, the electrons spread out singly into $e_g$: <b>high spin</b>. For $d^1$–$d^3$ and $d^8$–$d^{10}$ there is no choice and the spin state is fixed. Which ligands make $\Delta_o$ large? Experiment gives the <b>spectrochemical series</b>: $\ce{I-} < \ce{Br-} < \ce{Cl-} < \ce{F-} < \ce{OH-} < \ce{H2O} < \ce{NH3} < \text{en} < \ce{NO2-} < \ce{CN-} < \ce{CO}$. Ligands on the left are weak field; those on the right are strong field. $\ce{CN-}$ and $\ce{CO}$ are especially strong because they also accept electron density back from the metal ($\pi$-back bonding)."},
                {"t": "table", "head": ["d electrons", "High spin (P > Δo)", "Unpaired e−", "Low spin (Δo > P)", "Unpaired e−"], "rows": [
                    [r"$d^4$", r"$t_{2g}^3 e_g^1$", "4", r"$t_{2g}^4 e_g^0$", "2"],
                    [r"$d^5$", r"$t_{2g}^3 e_g^2$", "5", r"$t_{2g}^5 e_g^0$", "1"],
                    [r"$d^6$", r"$t_{2g}^4 e_g^2$", "4", r"$t_{2g}^6 e_g^0$", "0"],
                    [r"$d^7$", r"$t_{2g}^5 e_g^2$", "3", r"$t_{2g}^6 e_g^1$", "1"],
                ], "cap": r"Filling of d orbitals in an octahedral field for the four configurations that can switch spin state. Multiply the unpaired-electron count by the spin-only formula to get $\mu$: for example, high-spin $d^6$ has 4 unpaired electrons, 4.90 BM."},
                {"t": "p", "h": r"Crystal field theory also explains colour. When visible light is absorbed, an electron is promoted from $t_{2g}$ to $e_g$; the energy needed is usually close to $\Delta_o$, so a complex with a suitable gap absorbs part of the visible spectrum and transmits or reflects the <b>complementary colour</b>. $\ce{[Ti(H2O)6]^3+}$ ($d^1$) absorbs green-blue light and looks violet; hydrated $\ce{Cu^2+}$ looks blue, $\ce{Co(H2O)6^2+}$ pink and $\ce{Ni(H2O)6^2+}$ green. Changing the ligand changes $\Delta_o$, so the same metal ion can give different colours — $\ce{[Co(H2O)6]^2+}$ is pink while $\ce{[CoCl4]^2-}$ is deep blue. Ions with $d^0$ or $d^{10}$ configurations, such as $\ce{Sc^3+}$, $\ce{Ti^4+}$ and $\ce{Zn^2+}$, have no d–d transition and are colourless; the deep purple of $\ce{MnO4-}$ comes from charge transfer, not from d–d splitting."},
                {"t": "ex", "title": "Crystal field stabilisation of two iron(II) complexes", "q": r"Compare $\ce{[Fe(H2O)6]^2+}$ and $\ce{[Fe(CN)6]^4-}$ using crystal field theory: give the d-electron filling, number of unpaired electrons, spin-only magnetic moment and CFSE in terms of $\Delta_o$ (ignoring pairing energy where it is not extra).", "steps": [
                    {"h": r"<b>Both contain $\ce{Fe^2+}$:</b> Fe is $3d^6 4s^2$, so $\ce{Fe^2+}$ is $3d^6$."},
                    {"h": r"<b>Aqua complex:</b> $\ce{H2O}$ is a weak-field ligand ($\Delta_o < P$), so the filling is high spin, $t_{2g}^4 e_g^2$: 4 unpaired electrons, $\mu = \sqrt{4 \times 6} = 4.90\ \text{BM}$ (paramagnetic). CFSE $= [(-0.4)(4) + (0.6)(2)]\Delta_o = -0.4\Delta_o$."},
                    {"h": r"<b>Cyanido complex:</b> $\ce{CN-}$ is a strong-field ligand ($\Delta_o > P$), so the filling is low spin, $t_{2g}^6 e_g^0$: 0 unpaired electrons (diamagnetic). CFSE $= (-0.4)(6)\Delta_o + 2P = -2.4\Delta_o + 2P$; the term $-2.4\Delta_o$ outstrips the pairing cost, which is why pairing happens."},
                ], "ans": r"$\ce{[Fe(H2O)6]^2+}$: high spin $t_{2g}^4 e_g^2$, 4 unpaired, 4.90 BM, CFSE $= -0.4\Delta_o$. $\ce{[Fe(CN)6]^4-}$: low spin $t_{2g}^6$, 0 unpaired (diamagnetic), CFSE $= -2.4\Delta_o + 2P$."},
                {"t": "p", "h": r"Crystal field theory is a great advance on VBT, but it too has limits. It treats ligands as point charges and the metal–ligand bond as purely ionic, so it ignores <b>covalency and orbital overlap</b>. It cannot explain <b>why</b> the spectrochemical series has the order it does, or why neutral $\ce{CO}$ and $\ce{CN-}$ are strong-field while halide ions are weak — effects that depend on $\pi$-bonding. It does not explain the colours of species with no partly filled d shell, such as $\ce{MnO4-}$, nor the detailed spectra and magnetic properties of carbonyls. A fuller treatment needs molecular orbital theory, which you will meet later."},
                {"t": "check", "q": r"The CFSE, in terms of $\Delta_o$, of high-spin $\ce{[CoF6]^3-}$ is:", "opts": [r"$-2.4\Delta_o$", r"$-1.8\Delta_o$", r"$-0.4\Delta_o$", "0"], "ans": 2, "why": r"$\ce{Co^3+}$ is $3d^6$; in a weak field it is high spin, $t_{2g}^4 e_g^2$. CFSE $= (-0.4 \times 4 + 0.6 \times 2)\Delta_o = (-1.6 + 1.2)\Delta_o = -0.4\Delta_o$. The value $-2.4\Delta_o$ is for low spin $t_{2g}^6$."},
                {"t": "recall", "q": r"Why is $\ce{[Fe(CN)6]^4-}$ diamagnetic while $\ce{[Fe(H2O)6]^2+}$ has four unpaired electrons?", "a": r"Both are $d^6$ octahedral complexes. $\ce{CN-}$ is a strong-field ligand, so $\Delta_o > P$ and the six electrons pair in the $t_{2g}^3$ set: $t_{2g}^6$, zero unpaired, diamagnetic. $\ce{H2O}$ is a weak-field ligand, so $P > \Delta_o$ and the fourth and fifth electrons occupy $e_g$ singly: $t_{2g}^4 e_g^2$, four unpaired, paramagnetic."},
            ],
        },
        {
            "id": "stability-and-importance",
            "kicker": "5.5",
            "title": "Stability and why complexes matter",
            "blocks": [
                {"t": "lead", "h": r"The <b>stability</b> of a complex is measured by how far its formation equilibrium lies to the right. For $\ce{M + nL <=> ML_n}$ the equilibrium constant is the <b>stability constant</b> (formation constant) $\beta_n$: the larger $\beta_n$, the more stable the complex. Stability is a thermodynamic idea, different from <b>kinetic lability</b>: a <em>labile</em> complex exchanges its ligands quickly (most $\ce{Ni^2+}$ and $\ce{Cu^2+}$ complexes), while an <em>inert</em> complex exchanges them slowly ($\ce{[Co(NH3)6]^3+}$, $\ce{[Pt(CN)4]^2-}$). A complex can be thermodynamically stable yet slow to react, or unstable yet quick."},
                {"t": "formula", "tex": r"\beta_n = \frac{[\ce{ML_n}]}{[\ce{M}][\ce{L}]^n} = K_1 K_2 \cdots K_n", "note": r"Overall stability constant $\beta_n$ for $\ce{M + nL <=> ML_n}$. Each $K_i$ is a stepwise constant, and the overall constant is their product. $\beta_n > 1$ means products are favoured; very large values (often $10^{10}$ or more) mean the complex is almost completely formed when excess ligand is present. Units depend on $n$ and are usually omitted."},
                {"t": "p", "h": r"Why do chelating ligands give unusually stable complexes? Forming one M–en bond pays the cost of breaking a M–water bond, so the energy hardly changes; but each bidentate en molecule brings two donor atoms and only one ligand particle has to be taken out of solution to lock them both onto the metal. The number of free particles therefore rises, entropy increases, and the equilibrium shifts strongly towards the chelate. This is the <b>chelate effect</b>: $\ce{[Ni(en)3]^2+}$ is far more stable than $\ce{[Ni(NH3)6]^2+}$ even though both bind six nitrogen atoms. The five-membered rings formed by ligands such as en and oxalate are also strain-free and resist displacement."},
                {"t": "p", "h": r"In <b>qualitative analysis</b> complexes are used to identify and estimate ions. Nickel(II) reacts with dimethylglyoxime (DMG) in ammoniacal solution to give a bright red precipitate of $\ce{[Ni(dmg)2]}$, which is weighed to estimate nickel. $\ce{Cu^2+}$ gives the deep blue $\ce{[Cu(NH3)4]^2+}$; $\ce{Fe^3+}$ with thiocyanate gives the blood-red $\ce{[Fe(SCN)(H2O)5]^2+}$; $\ce{Fe^3+}$ with ferrocyanide gives Prussian blue, $\ce{Fe4[Fe(CN)6]3}$; and $\ce{AgCl}$ dissolves in excess ammonia as $\ce{[Ag(NH3)2]+}$. Complexation also sharpens many redox titrations by stabilising a particular oxidation state."},
                {"t": "p", "h": r"In <b>metallurgy</b>, complex formation extracts metals from low-grade ores. Gold and silver dissolve in dilute sodium cyanide solution in the presence of air, giving soluble $\ce{[Au(CN)2]-}$ or $\ce{[Ag(CN)2]-}$; the metal is then displaced by adding zinc: $\ce{2[Au(CN)2]- + Zn -> [Zn(CN)4]^2- + 2Au}$. Nickel is purified by the Mond process: impure nickel reacts with carbon monoxide at about 330 K to form volatile $\ce{[Ni(CO)4]}$, which decomposes again to pure nickel and CO when heated to about 450–470 K. In both processes the metal is carried through the gas or solution as a complex and released elsewhere."},
                {"t": "p", "h": r"Life itself runs on coordination compounds. <b>Haemoglobin</b> carries oxygen using an iron(II) centre held by four nitrogen atoms of a porphyrin ring; <b>chlorophyll</b>, which captures light in photosynthesis, holds magnesium in a similar ring; <b>vitamin B12</b> (cyanocobalamin) has cobalt at its heart. In medicine, <b>cis-platin</b>, cis-$\ce{[Pt(NH3)2Cl2]}$, binds to DNA in cancer cells and blocks their division, and <b>EDTA</b> is given (as its calcium–sodium salt) to treat lead poisoning: the hexadentate ligand wraps around $\ce{Pb^2+}$ to form a stable, water-soluble complex that the kidneys excrete. In industry, rhodium–phosphine complexes are homogeneous catalysts for hydroformylation, and Wilkinson’s catalyst, $\ce{[RhCl(PPh3)3]}$, hydrogenates alkenes selectively."},
                {"t": "ex", "title": "Calculating a stability constant from equilibrium concentrations", "q": r"For $\ce{Cu^2+ + 4NH3 <=> [Cu(NH3)4]^2+}$ at 298 K, an equilibrium mixture contains $[\ce{Cu^2+}] = 1.0 \times 10^{-4}\ \text{M}$, $[\ce{NH3}] = 0.10\ \text{M}$ and $[\ce{[Cu(NH3)4]^2+}] = 0.050\ \text{M}$. Calculate the overall stability constant $\beta_4$ and comment on the position of the equilibrium.", "steps": [
                    {"h": r"<b>Write the expression:</b> $\beta_4 = \dfrac{[\ce{[Cu(NH3)4]^2+}]}{[\ce{Cu^2+}][\ce{NH3}]^4}$."},
                    {"h": r"<b>Substitute:</b> $[\ce{NH3}]^4 = (0.10)^4 = 1.0 \times 10^{-4}$. So $\beta_4 = \dfrac{0.050}{(1.0 \times 10^{-4})(1.0 \times 10^{-4})} = \dfrac{0.050}{1.0 \times 10^{-8}}$."},
                    {"h": r"<b>Evaluate:</b> $\beta_4 = 5.0 \times 10^6$ (units $\text{L}^4\ \text{mol}^{-4}$, usually omitted)."},
                ], "ans": r"$\beta_4 = 5.0 \times 10^6$. The constant is large, so the equilibrium lies well to the right: with excess ammonia, almost all the copper exists as $\ce{[Cu(NH3)4]^2+}$."},
                {"t": "tip", "title": "Answering ‘arrange in order’ questions", "h": r"Three rules settle most comparisons. (1) <b>Stability:</b> chelated > analogous monodentate ($\ce{[Ni(en)3]^2+} > \ce{[Ni(NH3)6]^2+}$); higher charge and smaller metal ion give stronger bonding, so $\ce{[Co(NH3)6]^3+} > \ce{[Co(NH3)6]^2+}$ and M–N bonds are shorter in the Co(III) complex. (2) <b>Magnetic moment:</b> larger number of unpaired electrons means larger $\mu$; among $d^n$ ions, $\ce{Mn^2+}$ ($n = 5$, 5.92 BM) > $\ce{Cr^3+}$ ($n = 3$, 3.87 BM) > $\ce{Ni^2+}$ ($n = 2$, 2.83 BM) > $\ce{Cu^2+}$ ($n = 1$, 1.73 BM). (3) <b>Spin state:</b> strong-field ligands give low spin and smaller $\mu$ than weak-field ligands for the same $d^4$–$d^7$ ion."},
                {"t": "check", "q": r"The stability constant of $\ce{[Ni(en)3]^2+}$ is much larger than that of $\ce{[Ni(NH3)6]^2+}$. This is mainly because:", "opts": ["en is a charged ligand whereas NH3 is neutral", "chelation binds six donor atoms with only three ligand particles, giving a favourable entropy change", "NH3 is a weaker base than en, so it dissociates completely", r"$\ce{[Ni(NH3)6]^2+}$ is inner orbital while $\ce{[Ni(en)3]^2+}$ is outer orbital"], "ans": 1, "why": r"Both ligands are neutral and bond through nitrogen. The bidentate en forms three stable five-membered chelate rings, and replacing six monodentate aqua ligands needs only three en particles instead of six, so more particles are freed and $\Delta S$ is more positive: the chelate effect."},
                {"t": "recall", "q": "Why is EDTA given in lead poisoning, and why is it given as its calcium–sodium salt?", "a": r"EDTA is a hexadentate chelating ligand that wraps around $\ce{Pb^2+}$ (through two N and four O donor atoms) forming an extremely stable, water-soluble complex that is excreted, lowering the toxic lead level in blood. The calcium–sodium salt is used because the free acid would strip calcium from the body; lead displaces calcium from the complex since the Pb–EDTA complex is more stable."},
            ],
        },
    ],
    "recap": [
        {"term": "Werner’s theory", "text": "Primary valence = ionisable oxidation state; secondary valence = non-ionisable coordination number with a fixed geometry. Double salts give all ions in water; complexes keep their coordination entity intact."},
        {"term": "Ligands and denticity", "text": r"Unidentate: $\ce{NH3}$, $\ce{Cl-}$, $\ce{CN-}$, $\ce{CO}$. Bidentate: en, oxalate. Hexadentate: $\ce{EDTA^4-}$. Ambidentate: $\ce{NO2-}$, $\ce{SCN-}$. Chelation gives rings and extra stability (chelate effect)."},
        {"term": "Nomenclature and isomerism", "text": r"Ligands alphabetical, anionic ligands end in -o, neutral keep their names (ammine, aqua), metal oxidation state in Roman numerals, anionic complex ends in -ate. Isomers: ionisation, coordination, hydrate, linkage, cis/trans, optical."},
        {"term": "Valence bond theory", "text": r"Strong-field ligands pair d electrons: $d^2sp^3$ octahedral inner orbital, $dsp^2$ square planar. Weak-field ligands: $sp^3d^2$ outer orbital, $sp^3$ tetrahedral. Unpaired electrons give $\mu = \sqrt{n(n+2)}$ BM. VBT does not explain colour."},
        {"term": "Crystal field theory", "text": r"Octahedral: $e_g$ raised $+0.6\Delta_o$, $t_{2g}$ lowered $-0.4\Delta_o$; tetrahedral $\Delta_t = \tfrac{4}{9}\Delta_o$. If $\Delta_o > P$ low spin; if $P > \Delta_o$ high spin (only $d^4$–$d^7$). CFSE $= (-0.4x + 0.6y)\Delta_o + n_pP$. Colour is the complement of the d–d light absorbed."},
        {"term": "Stability and uses", "text": r"Larger $\beta_n$ means more stable; labile (fast exchange) differs from inert (slow). Uses: Ni–DMG red precipitate, Prussian blue, $\ce{[Au(CN)2]-}$ leaching, Mond process, cisplatin, EDTA for lead poisoning, haemoglobin (Fe), chlorophyll (Mg), vitamin B12 (Co), Wilkinson’s catalyst (Rh)."},
    ],
    "bank": {
        "mcq": [
            {"q": r"The oxidation state of chromium in $\ce{K[Cr(C2O4)2(H2O)2]}$ is:", "opts": ["+2", "+3", "+4", "+6"], "ans": 1, "why": r"The complex ion carries charge $-1$ (one $\ce{K+}$ outside). Two oxalate ions contribute $2(-2) = -4$ and two neutral water molecules contribute 0. So $x - 4 = -1$, giving $x = +3$."},
            {"q": "Which of the following complexes is diamagnetic?", "opts": [r"$\ce{[CoF6]^3-}$", r"$\ce{[Fe(CN)6]^3-}$", r"$\ce{[Fe(CN)6]^4-}$", r"$\ce{[NiCl4]^2-}$"], "ans": 2, "why": r"$\ce{Fe^2+}$ is $3d^6$; $\ce{CN-}$ is a strong-field ligand, so the six electrons pair in $t_{2g}$ ($t_{2g}^6$) and the complex is diamagnetic. $\ce{[CoF6]^3-}$ (high spin $3d^6$, 4 unpaired), $\ce{[Fe(CN)6]^3-}$ ($3d^5$, low spin, 1 unpaired) and $\ce{[NiCl4]^2-}$ ($3d^8$, 2 unpaired) are all paramagnetic."},
            {"q": r"The IUPAC name of $\ce{[Co(NH3)5Cl]Cl2}$ is:", "opts": ["Pentaamminechloridocobalt(III) chloride", "Pentaamminechlorocobalt(III) chloride", "Chloridopentaamminecobalt(III) chloride", "Pentaamminechloridocobalt(II) chloride"], "ans": 0, "why": r"Ligands are named alphabetically (ammine before chlorido), five ammines take the prefix penta-, and chlorido carries the -o ending. Two outer $\ce{Cl-}$ balance a complex ion of charge $+1$, so Co is +3."},
            {"q": "Which of the following is an ambidentate ligand?", "opts": [r"$\ce{C2O4^2-}$", "en", r"$\ce{EDTA^4-}$", r"$\ce{SCN-}$"], "ans": 3, "why": r"$\ce{SCN-}$ can bind through either sulfur (thiocyanato-S) or nitrogen (thiocyanato-N), so it is ambidentate. Oxalate and EDTA are polydentate but bind through fixed donor atoms; en is bidentate through two nitrogens."},
            {"q": r"Which of the following complexes gives the greatest number of ions per formula unit in aqueous solution?", "opts": [r"$\ce{[Co(NH3)6]Cl3}$", r"$\ce{[Co(NH3)5Cl]Cl2}$", r"$\ce{[Co(NH3)4Cl2]Cl}$", r"$\ce{[Co(NH3)3Cl3]}$"], "ans": 0, "why": r"$\ce{[Co(NH3)6]Cl3}$ gives one complex cation and three $\ce{Cl-}$ ions: 4 ions. The next two give 3 and 2 ions, while $\ce{[Co(NH3)3Cl3]}$ is neutral and gives no ions."},
        ],
        "ar": [
            {"assertion": r"$\ce{[Ni(CO)4]}$ is tetrahedral and diamagnetic.", "reason": r"In $\ce{[Ni(CO)4]}$ nickel is in the zero oxidation state with a $3d^{10}$ configuration; $sp^3$ hybridisation gives a tetrahedral complex with all electrons paired.", "ans": 0, "why": r"Both statements are true and the reason correctly explains the assertion. Neutral Ni(0) is $3d^{10}$, CO is a neutral unidentate ligand, and the four $sp^3$ hybrids give a tetrahedral, diamagnetic molecule."},
            {"assertion": r"cis-$\ce{[Pt(NH3)2Cl2]}$ (cis-platin) is used as an anticancer drug.", "reason": "The trans isomer binds to DNA more effectively than the cis isomer.", "ans": 2, "why": "The assertion is true, but the reason is false: the trans isomer is clinically inactive. cis-Platin binds through N atoms of adjacent guanine bases on DNA, forming cross-links that stop replication."},
        ],
        "vsa": [
            {"q": "Define denticity of a ligand. Give one example each of a bidentate and a hexadentate ligand.", "a": r"Denticity is the number of donor atoms through which one ligand binds to the central metal ion. Bidentate: ethylenediamine (en, bonds through two N atoms) or oxalate ion ($\ce{C2O4^2-}$, through two O atoms). Hexadentate: $\ce{EDTA^4-}$, which bonds through two nitrogen and four oxygen atoms."},
            {"q": r"Write the IUPAC name of $\ce{[Co(en)2Cl2]Cl}$ and state the oxidation state of cobalt in it.", "a": r"The ligands are two chlorido (before ethylenediamine alphabetically, using bis- for the two en) and two ethylenediamine; the complex ion is $+1$ because one $\ce{Cl-}$ lies outside. Name: <b>dichloridobis(ethylenediamine)cobalt(III) chloride</b>. Oxidation state: $x + 2(-1) = +1$, so $x = +3$."},
            {"q": r"Why is $\ce{[Fe(CN)6]^3-}$ paramagnetic with one unpaired electron while $\ce{[Fe(CN)6]^4-}$ is diamagnetic?", "a": r"Both complexes are octahedral and inner orbital ($d^2sp^3$), because $\ce{CN-}$ is a strong-field ligand that pairs the d electrons. In $\ce{[Fe(CN)6]^3-}$ iron is $\ce{Fe^3+}$ ($3d^5$), which becomes $t_{2g}^5$: one unpaired electron, $\mu = 1.73$ BM, paramagnetic. In $\ce{[Fe(CN)6]^4-}$ iron is $\ce{Fe^2+}$ ($3d^6$), which becomes $t_{2g}^6$: all paired, $\mu = 0$, diamagnetic."},
        ],
        "sa": [
            {"q": r"Distinguish between a double salt and a coordination compound, giving one example of each. How would you distinguish $\ce{[Co(NH3)6]Cl3}$ from $\ce{[Co(NH3)5Cl]Cl2}$ using aqueous $\ce{AgNO3}$?", "a": r"A double salt (e.g. Mohr’s salt, $\ce{FeSO4.(NH4)2SO4.6H2O}$) dissolves in water to give all its constituent ions, so tests for each ion succeed. A coordination compound (e.g. $\ce{K4[Fe(CN)6]}$) keeps its complex ion intact: only the outer-sphere ions are released, and the complex ion shows its own reactions. With aqueous $\ce{AgNO3}$, $\ce{[Co(NH3)6]Cl3}$ precipitates 3 mol of white $\ce{AgCl}$ per mole (all three chlorides are outer-sphere ions), whereas $\ce{[Co(NH3)5Cl]Cl2}$ precipitates only 2 mol of $\ce{AgCl}$ because one chloride is bound inside the coordination sphere."},
            {"q": r"Describe the splitting of the d orbitals in an octahedral crystal field. Explain why $\ce{[Ti(H2O)6]^3+}$ is coloured while $\ce{[Sc(H2O)6]^3+}$ is colourless.", "a": r"In an octahedral field the five d orbitals split into a lower $t_{2g}$ set ($d_{xy}$, $d_{yz}$, $d_{xz}$), stabilised by $0.4\Delta_o$, and a higher $e_g$ set ($d_{x^2-y^2}$, $d_{z^2}$), raised by $0.6\Delta_o$. The total separation is $\Delta_o$. $\ce{Ti^3+}$ is $3d^1$: its single electron occupies $t_{2g}$ and can absorb visible light (about 500 nm, green) to jump to $e_g$. The light left over appears violet, the complementary colour. $\ce{Sc^3+}$ is $3d^0$; it has no d electron to promote, no d–d transition, and is therefore colourless."},
            {"q": r"Account for the following: (a) $\ce{[Ni(CO)4]}$ is tetrahedral whereas $\ce{[Ni(CN)4]^2-}$ is square planar. (b) $\ce{[Ni(en)3]^2+}$ is much more stable than $\ce{[Ni(NH3)6]^2+}$. (c) $\ce{EDTA}$ is used in the treatment of lead poisoning.", "a": r"(a) In $\ce{[Ni(CO)4]}$ nickel is Ni(0), $3d^{10}$: all electrons are paired, so four $sp^3$ hybrid orbitals accept the four CO lone pairs and the shape is tetrahedral. In $\ce{[Ni(CN)4]^2-}$ nickel is $\ce{Ni^2+}$, $3d^8$; the strong-field $\ce{CN-}$ pairs the two unpaired d electrons, leaving one 3d orbital empty, and $dsp^2$ hybridisation gives a square planar, diamagnetic complex. (b) en is bidentate and forms three stable five-membered chelate rings; binding six donor atoms needs only three en particles instead of six $\ce{NH3}$ molecules, so more particles are free and the entropy term favours the chelate (chelate effect). (c) $\ce{EDTA^4-}$ is a hexadentate chelating ligand that forms a very stable, water-soluble complex with $\ce{Pb^2+}$, which is then excreted; the ligand is given as its calcium–sodium salt because lead displaces calcium from the complex."},
        ],
        "la": [
            {"q": r"(a) Compare the magnetic behaviour and crystal field stabilisation of $\ce{[Fe(H2O)6]^2+}$ and $\ce{[Fe(CN)6]^4-}$ using crystal field theory, including the spin-only magnetic moment of each. (b) Explain why the cyanido complex is diamagnetic even though both contain $\ce{Fe^2+}$ ($3d^6$). (c) State two limitations of crystal field theory.", "a": r"(a) In $\ce{[Fe(H2O)6]^2+}$, $\ce{H2O}$ is a weak-field ligand ($\Delta_o < P$), so $\ce{Fe^2+}$ ($3d^6$) is high spin: $t_{2g}^4 e_g^2$, four unpaired electrons, $\mu = \sqrt{4 \times 6} = 4.90$ BM, paramagnetic. CFSE $= (-0.4 \times 4 + 0.6 \times 2)\Delta_o = -0.4\Delta_o$. In $\ce{[Fe(CN)6]^4-}$, $\ce{CN-}$ is a strong-field ligand ($\Delta_o > P$), so the complex is low spin: $t_{2g}^6 e_g^0$, zero unpaired electrons, $\mu = 0$, diamagnetic. CFSE $= -2.4\Delta_o + 2P$. (b) Pairing the two electrons that would occupy $e_g$ costs $2P$, but it avoids placing them in the strongly antibonding $e_g$ orbitals and gains $2.0\Delta_o$ extra stabilisation. Because $\Delta_o$ for $\ce{CN-}$ exceeds $P$, the low-spin pairing is favoured and all electrons are paired. (c) CFT treats the metal–ligand bond as purely electrostatic, ignores covalent character and $\pi$-back bonding, cannot derive the spectrochemical series or explain charge-transfer colour such as that of $\ce{MnO4-}$."},
            {"q": r"(a) State the main postulates of valence bond theory as applied to coordination compounds. (b) Use it to explain the hybridisation, geometry and magnetic behaviour of $\ce{[Co(NH3)6]^3+}$ and $\ce{[Ni(CO)4]}$. (c) Give two limitations of valence bond theory.", "a": r"(a) A ligand donates a lone pair into an empty metal orbital forming a coordinate bond; the metal’s empty orbitals hybridise to give a set of equivalent orbitals whose geometry matches the complex ($sp^3$ tetrahedral, $dsp^2$ square planar, $d^2sp^3$ inner-orbital octahedral, $sp^3d^2$ outer-orbital octahedral); if strong-field ligands pair the d electrons an inner (n−1)d orbital is used, otherwise outer nd orbitals are used; the number of unpaired electrons left determines the magnetic property. (b) In $\ce{[Co(NH3)6]^3+}$, $\ce{Co^3+}$ is $3d^6$ and $\ce{NH3}$ pairs the electrons, so two 3d orbitals take part in $d^2sp^3$ hybridisation: octahedral, inner orbital, no unpaired electrons, diamagnetic. In $\ce{[Ni(CO)4]}$, Ni(0) is $3d^{10}$ with all electrons paired; $sp^3$ hybridisation gives a tetrahedral, diamagnetic complex. (c) VBT does not explain the colour of complexes (d–d transitions), cannot predict or explain the order of ligand field strengths (spectrochemical series), and does not account quantitatively for magnetic moments, spectra or the stability of complexes."},
        ],
        "cb": [
            {"title": "cis-Platin: geometry matters", "intro": r"Cis-platin, cis-$\ce{[Pt(NH3)2Cl2]}$, is a square planar complex used in chemotherapy for several cancers. It is prepared from $\ce{K2[PtCl4]}$ and ammonia, and is diamagnetic. Its geometrical isomer, trans-$\ce{[Pt(NH3)2Cl2]}$, has the same formula and bonding but no anticancer activity.", "parts": [
                {"q": r"Determine the oxidation state and coordination number of platinum in cis-platin, and state its hybridisation and magnetic behaviour.", "a": r"Two $\ce{NH3}$ are neutral and two $\ce{Cl-}$ contribute $-2$; the molecule is neutral, so Pt is +2. Coordination number is 4 (four donor atoms: two N and two Cl). $\ce{Pt^2+}$ is $5d^8$; strong-field ligands pair the d electrons and one 5d orbital takes part in $dsp^2$ hybridisation, giving a square planar complex with 0 unpaired electrons (diamagnetic).", "m": 2},
                {"q": "Explain, with the help of the structures, why cis-platin is active against tumours while the trans isomer is not.", "a": r"In cis-platin the two chlorido ligands are adjacent (90° apart) and the two ammines are adjacent. In the trans isomer identical ligands are opposite (180° apart). Cis-platin binds to DNA by replacing its labile chloride ligands with nitrogen atoms of adjacent guanine bases, forming intrastrand cross-links that bend the DNA and stop replication, so the cell dies. The trans geometry places the leaving groups on opposite sides and cannot form the same cross-links efficiently; its adducts do not block replication in the same way, so transplatin is clinically inactive. (Either the cis or trans diagram should show Pt at the centre with four ligands forming a square.)", "m": 2},
                {"q": r"EDTA is a hexadentate ligand used to remove toxic metal ions. State how many donor atoms it has and which atoms they are.", "a": r"Six donor atoms: two nitrogen and four oxygen atoms.", "m": 1},
            ]},
        ],
    },
}


from content.chapters.deep.c05 import EXTRA as _AUTO_EXTRA

CHAPTER["sections"].extend(_AUTO_EXTRA)
