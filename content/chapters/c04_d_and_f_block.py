CHAPTER = {
    "slug": "d-and-f-block-elements",
    "number": 4,
    "unit_label": "Unit IV",
    "title": "The d- and f-Block Elements",
    "marks": 8,
    "minutes": 17,
    "accent": "#7b3fe4",
    "tagline": "Why a single purple crystal of potassium permanganate can colour a whole beaker, and why a pinch of europium makes a banknote glow red.",
    "emblem": r'''
<svg viewBox="0 0 240 240" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Four lobes of a d orbital with electrons around a nucleus">
  <circle cx="120" cy="120" r="104" fill="rgba(255,255,255,0.10)" stroke="rgba(255,255,255,0.55)" stroke-width="2" stroke-dasharray="4 8"/>
  <g stroke="rgba(15,27,45,0.30)" stroke-width="2">
    <path d="M120 120 C 94 90 94 56 120 34 C 146 56 146 90 120 120 Z" fill="#e6ff4d"/>
    <path d="M120 120 C 150 94 184 94 206 120 C 184 146 150 146 120 120 Z" fill="#fff"/>
    <path d="M120 120 C 146 150 146 184 120 206 C 94 184 94 150 120 120 Z" fill="#e6ff4d"/>
    <path d="M120 120 C 90 146 56 146 34 120 C 56 94 90 94 120 120 Z" fill="#fff"/>
  </g>
  <circle cx="120" cy="120" r="13" fill="#fff" stroke="rgba(15,27,45,0.45)" stroke-width="2.5"/>
  <g fill="#0f1b2d" opacity="0.78">
    <circle cx="120" cy="64" r="5"/><circle cx="176" cy="120" r="5"/><circle cx="120" cy="176" r="5"/><circle cx="64" cy="120" r="5"/>
  </g>
  <path d="M196 34 l4 9 9 4 -9 4 -4 9 -4 -9 -9 -4 9 -4 z" fill="#e6ff4d"/>
  <path d="M38 46 l3 6 6 3 -6 3 -3 6 -3 -6 -6 -3 6 -3 z" fill="rgba(255,255,255,0.8)"/>
</svg>''',
    "hook": [
        "Drop one tiny crystal of potassium permanganate into a beaker of water and the whole litre turns a purple so deep it seems impossible from so little solid. Leave a steel nail in damp air and within days it is flaking orange-brown rust. Both are ordinary acts of the same band of metals — the d-block — whose partly filled d orbitals hand them colour, magnetism and a restless range of oxidation states.",
        "The f-block is stranger still. Tucked below the main table like two hidden rows, its electrons sit deep inside the atom, so neighbouring elements are almost identical in size and chemistry. That sameness makes them hard to separate, yet it is exactly what makes rare-earth phosphors, powerful magnets and nuclear fuels possible.",
    ],
    "objectives": [
        "write the general electronic configurations of the d- and f-block elements and explain the anomalies of chromium and copper",
        "relate trends in atomic radius, ionisation enthalpy, oxidation state, colour and magnetism across the 3d series to the filling of d orbitals",
        "calculate spin-only magnetic moments from the number of unpaired electrons",
        "describe the preparation, structure and oxidising reactions of potassium permanganate and potassium dichromate",
        "explain lanthanoid contraction and compare the lanthanoids with the actinoids",
    ],
    "sections": [
        {
            "id": "where-they-sit",
            "kicker": "4.1",
            "title": "Where they sit and how they are built",
            "blocks": [
                {"t": "lead", "h": r"The periodic table is a map of where electrons live, and the <b>d-block</b> occupies the wide middle: groups 3 to 12, standing between the two columns of the s-block on the left and the six columns of the p-block on the right. Periods 4, 5 and 6 hold the complete <b>3d</b>, <b>4d</b> and <b>5d</b> series; period 7 begins the <b>6d</b> series, still unfinished. The <b>f-block</b> — the lanthanoids and actinoids — is parked in two separate rows at the bottom so that the table does not become impossibly wide."},
                {"t": "fig", "cap": r"An excerpt of the periodic table. The d-block fills groups 3–12 in periods 4–7: the 3d, 4d and 5d series are complete, while the 6d series is still being filled. The two f-block rows belong in periods 6 and 7 respectively.", "svg": r'''<svg class="fg" viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Periodic table excerpt showing the d block and the two f block rows">
  <text x="86" y="22" text-anchor="middle" class="lbl">s-block</text>
  <text x="263" y="22" text-anchor="middle" class="lbl">d-block · groups 3–12</text>
  <text x="500" y="22" text-anchor="middle" class="lbl">p-block</text>
  <g class="tiny" text-anchor="middle">
    <text x="130.5" y="49">3</text><text x="160" y="49">4</text><text x="189.5" y="49">5</text><text x="219" y="49">6</text><text x="248.5" y="49">7</text>
    <text x="278" y="49">8</text><text x="307.5" y="49">9</text><text x="337" y="49">10</text><text x="366.5" y="49">11</text><text x="396" y="49">12</text>
  </g>
  <g>
    <rect x="58" y="56" width="54.5" height="40" class="soft"/>
    <rect x="58" y="99" width="54.5" height="40" class="soft"/>
    <rect x="58" y="142" width="54.5" height="40" class="soft"/>
    <rect x="58" y="185" width="54.5" height="40" class="soft"/>
    <rect x="412" y="56" width="174.5" height="40" class="soft"/>
    <rect x="412" y="99" width="174.5" height="40" class="soft"/>
    <rect x="412" y="142" width="174.5" height="40" class="soft"/>
    <rect x="412" y="185" width="174.5" height="40" class="soft"/>
    <rect x="117" y="56" width="292.5" height="40" class="accfill"/>
    <rect x="117" y="99" width="292.5" height="40" class="accfill"/>
    <rect x="117" y="142" width="292.5" height="40" class="accfill"/>
    <rect x="117" y="185" width="292.5" height="40" class="accfill"/>
  </g>
  <g class="lbl" text-anchor="middle">
    <text x="263" y="81">3d series · Sc → Zn</text>
    <text x="263" y="124">4d series · Y → Cd</text>
    <text x="263" y="167">5d series · Hf → Hg</text>
    <text x="263" y="210">6d series · Rf → Cn (incomplete)</text>
  </g>
  <g class="lbl" text-anchor="middle">
    <text x="41" y="81">4</text><text x="41" y="124">5</text><text x="41" y="167">6</text><text x="41" y="210">7</text>
  </g>
  <rect x="130" y="240" width="456.5" height="30" class="hi"/>
  <rect x="130" y="276" width="456.5" height="30" class="hi"/>
  <text x="358" y="260" text-anchor="middle" class="lbl">4f series · lanthanoids (La → Lu)</text>
  <text x="358" y="296" text-anchor="middle" class="lbl">5f series · actinoids (Ac → Lr)</text>
  <text x="118" y="260" text-anchor="end" class="lbl">4f</text>
  <text x="118" y="296" text-anchor="end" class="lbl">5f</text>
  <text x="320" y="328" text-anchor="middle" class="note">La and Ac open the two rows; Ce–Lu and Th–Lr are the fourteen f-electron members of each series.</text>
</svg>'''},
                {"t": "p", "h": r"An electron entering a d orbital does so in the shell <em>one level below</em> the outermost one, so the general valence pattern of the d-block is $(n-1)d^{1-10}ns^{1-2}$. There are exceptions, forced by the extra stability of half-filled and completely filled subshells: chromium is $[\mathrm{Ar}]\,3d^5 4s^1$ and copper is $[\mathrm{Ar}]\,3d^{10}4s^1$. This leads to the working definition: a <b>transition element</b> is one that has a partly filled d subshell either in its ground-state atom or in one of its common oxidation states. Zinc, $[\mathrm{Ar}]\,3d^{10}4s^2$, fails on both counts — neither Zn nor $\ce{Zn^2+}$ ($3d^{10}$) has a partly filled d subshell — whereas copper qualifies, because $\ce{Cu^2+}$ is $3d^9$."},
                {"t": "formula", "tex": r"\text{d-block: }(n-1)d^{1-10}ns^{1-2}\qquad \text{lanthanoids: }[\mathrm{Xe}]\,4f^{1-14}5d^{0-1}6s^2\qquad \text{actinoids: }[\mathrm{Rn}]\,5f^{1-14}6d^{0-2}7s^2", "note": r"General valence patterns. The d electron enters the shell one below the outermost one; the 4f and 5f electrons enter a shell two levels below. Chromium and copper are the standard exceptions in the 3d series."},
                {"t": "key", "title": "Why chromium and copper break the rule", "h": r"The expected configurations are $3d^4 4s^2$ and $3d^9 4s^2$. In chromium the electron has moved from 4s into 3d to give the <b>half-filled</b> $3d^5 4s^1$; in copper it gives the <b>completely filled</b> $3d^{10} 4s^1$. Half-filled and full subshells enjoy extra exchange energy and symmetry, and the 3d–4s energy gap is small enough for the promotion to pay."},
                {"t": "table", "head": ["Z", "Element", "Ground-state configuration", "Point to note"], "rows": [
                    ["21", "Sc", r"$[\mathrm{Ar}]\,3d^1 4s^2$", "One 3d electron; Sc3+ is d0"],
                    ["22", "Ti", r"$[\mathrm{Ar}]\,3d^2 4s^2$", "Ti4+ is d0"],
                    ["23", "V", r"$[\mathrm{Ar}]\,3d^3 4s^2$", "Reaches +5"],
                    ["24", "Cr", r"$[\mathrm{Ar}]\,3d^5 4s^1$", "Half-filled 3d — exception"],
                    ["25", "Mn", r"$[\mathrm{Ar}]\,3d^5 4s^2$", "Half-filled 3d; reaches +7"],
                    ["26", "Fe", r"$[\mathrm{Ar}]\,3d^6 4s^2$", "Mainly +2 and +3"],
                    ["27", "Co", r"$[\mathrm{Ar}]\,3d^7 4s^2$", "+2 and +3"],
                    ["28", "Ni", r"$[\mathrm{Ar}]\,3d^8 4s^2$", "Mainly +2"],
                    ["29", "Cu", r"$[\mathrm{Ar}]\,3d^{10} 4s^1$", "Full 3d — exception"],
                    ["30", "Zn", r"$[\mathrm{Ar}]\,3d^{10} 4s^2$", "Not a transition element"],
                ], "cap": r"The 3d series. Only two atoms break the expected filling order, and only two elements (Cr and Cu) are usually singled out for it. Remember that Cu is a transition element even though Zn is not."},
                {"t": "p", "h": r"The fourteen elements that follow lanthanum (Ce–Lu) fill the 4f subshell and are called <b>lanthanoids</b>; the fourteen that follow actinium (Th–Lr) fill 5f and are <b>actinoids</b>. Their outer patterns are $[\mathrm{Xe}]\,4f^{1-14}5d^{0-1}6s^2$ and $[\mathrm{Rn}]\,5f^{1-14}6d^{0-2}7s^2$: the new electrons disappear into a deep inner shell while the outermost s level stays at 6s or 7s. Lanthanum itself is $[\mathrm{Xe}]\,5d^1 6s^2$ and lutetium is $[\mathrm{Xe}]\,4f^{14}5d^1 6s^2$. The actinoids are less regular: thorium is $[\mathrm{Rn}]\,6d^2 7s^2$ with no 5f electron at all, while uranium is $[\mathrm{Rn}]\,5f^3 6d^1 7s^2$."},
                {"t": "ex", "title": "Which ions are transition-metal ions?", "q": r"For each of $\ce{Sc^3+}$, $\ce{Cr^3+}$, $\ce{Cu^+}$ and $\ce{Zn^2+}$, write the electronic configuration and state whether it is a transition-metal ion.", "steps": [
                    {"h": r"<b>Sc (Z = 21):</b> $[\mathrm{Ar}]\,3d^1 4s^2 \rightarrow \ce{Sc^3+}$ is $[\mathrm{Ar}]\,3d^0$. With no d electron it is not a transition-metal ion."},
                    {"h": r"<b>Cr (Z = 24):</b> $[\mathrm{Ar}]\,3d^5 4s^1 \rightarrow \ce{Cr^3+}$ is $[\mathrm{Ar}]\,3d^3$. Three unpaired d electrons make it a transition-metal ion."},
                    {"h": r"<b>Cu (Z = 29):</b> $[\mathrm{Ar}]\,3d^{10} 4s^1 \rightarrow \ce{Cu+}$ is $[\mathrm{Ar}]\,3d^{10}$. The full d subshell disqualifies this ion (but $\ce{Cu^2+}$, $3d^9$, qualifies)."},
                    {"h": r"<b>Zn (Z = 30):</b> $[\mathrm{Ar}]\,3d^{10} 4s^2 \rightarrow \ce{Zn^2+}$ is $[\mathrm{Ar}]\,3d^{10}$. Again no partly filled d subshell."},
                ], "ans": r"Only $\ce{Cr^3+}$ is a transition-metal ion in this list."},
                {"t": "check", "q": "Which of the following elements is not classified as a transition element?", "opts": ["Chromium", "Manganese", "Zinc", "Copper"], "ans": 2, "why": r"Zinc is $[\mathrm{Ar}]\,3d^{10}4s^2$ and $\ce{Zn^2+}$ is $[\mathrm{Ar}]\,3d^{10}$; neither has a partly filled d subshell. Copper is $[\mathrm{Ar}]\,3d^{10}4s^1$ and $\ce{Cu^2+}$ is $3d^9$, so copper is a transition element."},
            ],
        },
        {
            "id": "general-properties",
            "kicker": "4.2",
            "title": "General properties of the transition elements",
            "blocks": [
                {"t": "lead", "h": r"Almost everything we admire about transition metals — hardness, shine, stubborn resistance to melting, appetite for forming alloys — comes from one structural fact: the (n−1)d and ns electrons are close in energy and both take part in metallic bonding. The result is high <b>enthalpy of atomisation</b> (the energy needed to pull one mole of atoms out of the solid), high melting points and high densities. Values peak near the middle of a series — chromium melts near 2180 K and tungsten at 3683 K — and fall towards the end as the d subshell fills; mercury, with a filled 5d shell, is a liquid at room temperature."},
                {"t": "p", "h": r"Across the 3d series, <b>atomic radii</b> fall from scandium to copper because the added d electrons shield the growing nuclear charge poorly; the fall is steep at first and then flattens. In the 4d and 5d series the radii are nearly constant, and the two series are almost identical in size because of the lanthanoid contraction (section 4.4). <b>Ionisation enthalpies</b> generally rise as the atoms shrink, but irregularly: chromium, manganese, zinc and copper have relatively high first values thanks to their stable $d^5$ and $d^{10}$ configurations."},
                {"t": "p", "h": r"The most striking feature of the block is <b>variable oxidation states</b>. Since (n−1)d and ns orbitals are close in energy, different numbers of electrons can be lost at moderate cost. Scandium is stuck at +3; manganese ranges from +2 to +7, the highest state in the 3d series; chromium shows +2, +3 and +6; iron is mainly +2 and +3. Early members can use many d electrons, while towards the end the d electrons are held more tightly after the ns electrons are gone, so +2 becomes the common state. Higher oxidation states are usually found in covalent oxides and oxo ions such as $\ce{MnO4-}$, $\ce{Cr2O7^2-}$, $\ce{V2O5}$ and $\ce{TiCl4}$."},
                {"t": "table", "head": ["Element", "Oxidation states shown", "Highest state", "Example of a high-state species"], "rows": [
                    ["Sc", "+3 only", "+3", r"$\ce{Sc2O3}$"],
                    ["Ti", "+2, +3, +4", "+4", r"$\ce{TiO2}$, $\ce{TiCl4}$"],
                    ["V", "+2, +3, +4, +5", "+5", r"$\ce{V2O5}$"],
                    ["Cr", "+2, +3, +6", "+6", r"$\ce{CrO4^2-}$, $\ce{Cr2O7^2-}$"],
                    ["Mn", "+2, +3, +4, +6, +7", "+7", r"$\ce{MnO4-}$"],
                    ["Fe", "+2, +3", "+3", r"$\ce{FeCl3}$, $\ce{Fe2O3}$"],
                    ["Co", "+2, +3", "+3", r"$\ce{Co2O3}$"],
                    ["Ni", "+2", "+2", r"$\ce{NiO}$"],
                    ["Cu", "+1, +2", "+2", r"$\ce{CuO}$, $\ce{CuCl2}$"],
                    ["Zn", "+2 only", "+2", r"$\ce{ZnO}$"],
                ], "cap": r"Oxidation states of the 3d series. The maximum rises to +7 at manganese and then falls; +2 is the common state for the later members."},
                {"t": "p", "h": r"Colour is the visible signature of a partly filled d subshell. In the free ion the five d orbitals have equal energy, but the electric field of surrounding ligands or water molecules splits them into levels a little apart. An electron can absorb light of the right wavelength to jump from a lower d level to a higher one — a <b>d–d transition</b>. That light is removed from the white light passing through, and the eye sees the <b>complementary colour</b>. So hydrated $\ce{Cu^2+}$ is blue, $\ce{Fe^2+}$ pale green, $\ce{Cr^3+}$ green, $\ce{Mn^2+}$ pink and $\ce{Ni^2+}$ green. Ions with $d^0$ or $d^{10}$ configurations — $\ce{Sc^3+}$, $\ce{Ti^4+}$ and $\ce{Zn^2+}$ — have no d electron to promote and are colourless. Intensely coloured $d^0$ species such as $\ce{MnO4-}$ get their colour from charge transfer instead."},
                {"t": "fig", "cap": r"Splitting of the five d orbitals in an octahedral field, and the origin of d–d colour. The eg orbitals point at the ligands and rise by 0.6Δo; the t2g orbitals lie between them and drop by 0.4Δo. Light of energy Δo lifts an electron from t2g to eg, and the colour seen is the complement of the colour absorbed.", "svg": r'''<svg class="fg" viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Octahedral splitting of d orbitals and a d-d electron transition">
  <text x="108" y="28" class="lbl">octahedral crystal field</text>
  <line x1="90" y1="300" x2="90" y2="48" class="line"/>
  <path d="M90 38 l-5 11 h10 z" fill="currentColor"/>
  <text x="68" y="178" text-anchor="middle" class="lbl" transform="rotate(-90 68 178)">energy →</text>
  <line x1="120" y1="170" x2="356" y2="170" class="dash"/>
  <line x1="160" y1="100" x2="220" y2="100" class="line"/>
  <line x1="250" y1="100" x2="310" y2="100" class="line"/>
  <line x1="150" y1="230" x2="205" y2="230" class="line"/>
  <line x1="215" y1="230" x2="270" y2="230" class="line"/>
  <line x1="280" y1="230" x2="335" y2="230" class="line"/>
  <text x="190" y="88" text-anchor="middle" class="lbl-s">d<tspan baseline-shift="sub" font-size="70%">x²−y²</tspan></text>
  <text x="280" y="88" text-anchor="middle" class="lbl-s">d<tspan baseline-shift="sub" font-size="70%">z²</tspan></text>
  <text x="177" y="252" text-anchor="middle" class="lbl-s">d<tspan baseline-shift="sub" font-size="70%">xy</tspan></text>
  <text x="242" y="252" text-anchor="middle" class="lbl-s">d<tspan baseline-shift="sub" font-size="70%">yz</tspan></text>
  <text x="307" y="252" text-anchor="middle" class="lbl-s">d<tspan baseline-shift="sub" font-size="70%">xz</tspan></text>
  <text x="352" y="104" class="lbl">e<tspan baseline-shift="sub" font-size="70%">g</tspan></text>
  <text x="352" y="234" class="lbl">t<tspan baseline-shift="sub" font-size="70%">2g</tspan></text>
  <line x1="380" y1="120" x2="380" y2="210" class="line"/>
  <path d="M380 104 l-6 12 h12 z" fill="currentColor"/>
  <path d="M380 228 l-6 -12 h12 z" fill="currentColor"/>
  <text x="394" y="174" class="lbl">Δ<tspan baseline-shift="sub" font-size="70%">o</tspan></text>
  <text x="400" y="100" class="lbl-s" style="fill:var(--accent)">+0.6Δo</text>
  <text x="400" y="234" class="lbl-s" style="fill:var(--accent)">−0.4Δo</text>
  <g class="note">
    <text x="430" y="136">a d electron jumps</text>
    <text x="430" y="158">from t2g to eg by</text>
    <text x="430" y="180">absorbing light of</text>
    <text x="430" y="202">energy Δo; we see</text>
    <text x="430" y="224">the complementary</text>
    <text x="430" y="246">colour.</text>
  </g>
  <text x="110" y="328" class="note">The average energy of the five d orbitals (dashed line) stays unchanged.</text>
</svg>'''},
                {"t": "formula", "tex": r"\mu = \sqrt{n(n+2)}\ \text{BM}", "note": r"Spin-only magnetic moment, where $n$ is the number of unpaired electrons; 1 BM $= 9.27 \times 10^{-24}\ \text{A m}^2$. Values: $n = 1 \rightarrow 1.73$ BM; $n = 2 \rightarrow 2.83$; $n = 3 \rightarrow 3.87$; $n = 4 \rightarrow 4.90$; $n = 5 \rightarrow 5.92$ BM. Paired electrons cancel. Thus $\ce{Ti^3+}$ ($3d^1$) gives 1.73 BM, $\ce{Mn^2+}$ and $\ce{Fe^3+}$ ($3d^5$) give 5.92 BM, and $\ce{Zn^2+}$ ($3d^{10}$, $n = 0$) is diamagnetic."},
                {"t": "ex", "title": "Spin-only moments of three ions", "q": r"Calculate the spin-only magnetic moments of $\ce{Fe^3+}$, $\ce{Ni^2+}$ and $\ce{Co^2+}$ in their usual high-spin states, and say whether each ion is paramagnetic or diamagnetic.", "steps": [
                    {"h": r"<b>$\ce{Fe^3+}$:</b> Fe is $[\mathrm{Ar}]\,3d^6 4s^2$, so $\ce{Fe^3+}$ is $3d^5$ with $n = 5$. $\mu = \sqrt{5 \times 7} = \sqrt{35} = 5.92\ \text{BM}$."},
                    {"h": r"<b>$\ce{Ni^2+}$:</b> Ni is $[\mathrm{Ar}]\,3d^8 4s^2$, so $\ce{Ni^2+}$ is $3d^8$ with $n = 2$. $\mu = \sqrt{2 \times 4} = \sqrt{8} = 2.83\ \text{BM}$."},
                    {"h": r"<b>$\ce{Co^2+}$:</b> Co is $[\mathrm{Ar}]\,3d^7 4s^2$, so $\ce{Co^2+}$ is $3d^7$ with $n = 3$. $\mu = \sqrt{3 \times 5} = \sqrt{15} = 3.87\ \text{BM}$."},
                ], "ans": r"5.92 BM, 2.83 BM and 3.87 BM respectively. All three have unpaired d electrons, so all are <b>paramagnetic</b>."},
                {"t": "list", "items": [
                    r"<b>Complex formation.</b> Small, highly charged ions with vacant d orbitals accept lone pairs from ligands, giving species such as $\ce{[Fe(CN)6]^3-}$ and $\ce{[Cu(NH3)4]^2+}$; this chemistry is developed in Chapter 5.",
                    r"<b>Catalysis.</b> Variable oxidation states and adsorbent surfaces make transition metals excellent catalysts: iron in the Haber process, $\ce{V2O5}$ in the contact process, nickel in the hydrogenation of oils, and platinum–rhodium in catalytic converters.",
                    r"<b>Interstitial compounds.</b> Small atoms such as H, C and N lodge in the gaps of the metal lattice, making the solid harder and higher-melting while it remains chemically inert and usually keeps metallic conductivity ($\ce{TiC}$, $\ce{Fe3C}$, steel).",
                    r"<b>Alloys.</b> Atoms of similar size substitute readily in the lattice: brass (Cu–Zn), bronze (Cu–Sn), steel (Fe–C) and stainless steel (Fe–Cr–Ni). Alloying tunes hardness, corrosion resistance and melting point.",
                ]},
                {"t": "check", "q": r"Which of the following aqueous ions is colourless?", "opts": [r"$\ce{[Ti(H2O)6]^3+}$", r"$\ce{[Cr(H2O)6]^3+}$", r"$\ce{[Cu(H2O)6]^2+}$", r"$\ce{[Zn(H2O)6]^2+}$"], "ans": 3, "why": r"$\ce{Zn^2+}$ is $3d^{10}$. With a completely filled d subshell no d–d transition is possible, so the ion is colourless. $\ce{Ti^3+}$ ($3d^1$), $\ce{Cr^3+}$ ($3d^3$) and $\ce{Cu^2+}$ ($3d^9$) are coloured."},
            ],
        },
        {
            "id": "kmno4-dichromate",
            "kicker": "4.3",
            "title": "Potassium permanganate and potassium dichromate",
            "blocks": [
                {"t": "lead", "h": r"Two potassium salts dominate the laboratory chemistry of the 3d series. <b>Potassium permanganate</b>, $\ce{KMnO4}$, forms deep purple crystals; <b>potassium dichromate</b>, $\ce{K2Cr2O7}$, forms bright orange crystals. Both are powerful oxidising agents because a metal sits in a high oxidation state — Mn(+7) and Cr(+6) — surrounded by oxygen. Both are made from cheap minerals: pyrolusite, $\ce{MnO2}$, and chromite ore, $\ce{FeCr2O4}$."},
                {"t": "p", "h": r"To prepare $\ce{KMnO4}$, finely powdered $\ce{MnO2}$ is fused with potassium hydroxide in the presence of air (or with $\ce{KNO3}$), giving green potassium manganate; the manganate is then oxidised to permanganate. In acidic or neutral solution manganate disproportionates by itself, Mn(+6) rising to Mn(+7) and falling to Mn(+4): $\ce{2MnO2 + 4KOH + O2 -> 2K2MnO4 + 2H2O}$, followed by $\ce{3MnO4^2- + 4H+ -> 2MnO4- + MnO2 + 2H2O}$. Electrolytic oxidation of alkaline manganate is used industrially, because it avoids throwing away manganese as $\ce{MnO2}$."},
                {"t": "fig", "cap": r"The three faces of potassium permanganate. The product depends on the medium: in acid, Mn(+7) falls all the way to colourless Mn(+2), taking five electrons; in neutral or faintly alkaline solution it stops at brown $\ce{MnO2}$ (+4, three electrons); in strongly alkaline solution it stops at green manganate, Mn(+6) (one electron).", "svg": r'''<svg class="fg" viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Flowchart of potassium permanganate reactions in acidic, neutral and alkaline media">
  <rect x="36" y="118" width="168" height="104" rx="16" class="paper"/>
  <text x="120" y="158" text-anchor="middle" class="big">KMnO₄</text>
  <text x="120" y="184" text-anchor="middle" class="lbl-s">deep purple</text>
  <text x="120" y="204" text-anchor="middle" class="lbl-s">Mn +7, 3d⁰</text>
  <path d="M204 150 C 252 150 262 62 308 62" class="line"/>
  <path d="M318 62 l-13 -6 v12 z" fill="currentColor"/>
  <path d="M204 170 L 312 170" class="line"/>
  <path d="M320 170 l-13 -6 v12 z" fill="currentColor"/>
  <path d="M204 190 C 252 190 262 278 308 278" class="line"/>
  <path d="M318 278 l-13 -6 v12 z" fill="currentColor"/>
  <rect x="320" y="26" width="288" height="72" rx="14" class="accfill"/>
  <text x="334" y="50" class="lbl">Acidic medium</text>
  <text x="334" y="70" class="lbl-s">MnO₄⁻ + 8H⁺ + 5e⁻ → Mn²⁺ + 4H₂O</text>
  <text x="334" y="88" class="note">colourless Mn²⁺; five electrons per Mn</text>
  <rect x="320" y="134" width="288" height="72" rx="14" class="accfill"/>
  <text x="334" y="158" class="lbl">Neutral or faintly alkaline medium</text>
  <text x="334" y="178" class="lbl-s">MnO₄⁻ + 2H₂O + 3e⁻ → MnO₂ + 4OH⁻</text>
  <text x="334" y="196" class="note">brown precipitate MnO₂ (+4); three electrons</text>
  <rect x="320" y="242" width="288" height="72" rx="14" class="accfill"/>
  <text x="334" y="266" class="lbl">Strongly alkaline medium</text>
  <text x="334" y="286" class="lbl-s">MnO₄⁻ + e⁻ → MnO₄²⁻</text>
  <text x="334" y="304" class="note">green manganate (+6); one electron</text>
</svg>'''},
                {"t": "p", "h": r"In <b>acidic medium</b> the half-reaction is $\ce{MnO4- + 8H+ + 5e- -> Mn^2+ + 4H2O}$ ($E^\circ = +1.52\ \text{V}$), so each permanganate ion takes five electrons and the purple colour fades to the faint pink of dilute $\ce{Mn^2+}$. Acidified permanganate oxidises $\ce{Fe^2+}$ to $\ce{Fe^3+}$, oxalate to $\ce{CO2}$, iodide to $\ce{I2}$, hydrogen sulfide to sulfur, sulfite to sulfate and nitrite to nitrate. Two standard equations are $\ce{2MnO4- + 5C2O4^2- + 16H+ -> 2Mn^2+ + 10CO2 + 8H2O}$ and $\ce{MnO4- + 8H+ + 5Fe^2+ -> Mn^2+ + 5Fe^3+ + 4H2O}$. In neutral or faintly alkaline solution, $\ce{MnO4- + 2H2O + 3e- -> MnO2 + 4OH-}$; iodide is taken as far as iodate, $\ce{2MnO4- + H2O + I- -> 2MnO2 + 2OH- + IO3-}$. In strongly alkaline solution $\ce{MnO4- + e- -> MnO4^2-}$ gives the green manganate ion."},
                {"t": "p", "h": r"Potassium dichromate starts from <b>chromite ore</b>. The ore is fused with sodium carbonate or hydroxide in air to give yellow sodium chromate; acidification turns chromate into dichromate, and adding potassium chloride precipitates the less soluble orange $\ce{K2Cr2O7}$. The equations are $\ce{4FeCr2O4 + 8Na2CO3 + 7O2 -> 8Na2CrO4 + 2Fe2O3 + 8CO2}$, $\ce{2Na2CrO4 + 2H+ -> Na2Cr2O7 + H2O}$ and $\ce{Na2Cr2O7 + 2KCl -> K2Cr2O7 + 2NaCl}$. Chromate and dichromate interconvert in water: $\ce{2CrO4^2- + 2H+ <=> Cr2O7^2- + H2O}$. The chromate ion is tetrahedral; in dichromate two such tetrahedra share one oxygen corner, forming a Cr–O–Cr bridge. Acid shifts the equilibrium to the orange right; alkali shifts it back to the yellow left."},
                {"t": "p", "h": r"In acidic medium dichromate is a strong oxidant: $\ce{Cr2O7^2- + 14H+ + 6e- -> 2Cr^3+ + 7H2O}$ ($E^\circ = +1.33\ \text{V}$). Each dichromate ion accepts six electrons and forms green $\ce{Cr^3+}$, so the orange colour gives way to green. It oxidises $\ce{Fe^2+}$, iodide, hydrogen sulfide and tin(II): $\ce{Cr2O7^2- + 14H+ + 6Fe^2+ -> 2Cr^3+ + 6Fe^3+ + 7H2O}$, $\ce{Cr2O7^2- + 14H+ + 6I- -> 2Cr^3+ + 3I2 + 7H2O}$ and $\ce{Cr2O7^2- + 8H+ + 3H2S -> 2Cr^3+ + 3S + 7H2O}$. Ethanol is oxidised as well; with excess dichromate it gives ethanoic acid, $\ce{3C2H5OH + 2Cr2O7^2- + 16H+ -> 3CH3COOH + 4Cr^3+ + 11H2O}$."},
                {"t": "table", "head": ["Property", "KMnO4", "K2Cr2O7"], "rows": [
                    ["Colour of solid and solution", "Deep purple", "Orange"],
                    ["Oxidation state of the metal", "+7, $3d^0$", "+6, $3d^0$"],
                    ["Structure of the ion", "Tetrahedral $\\ce{MnO4-}$", "Two tetrahedra sharing one O: $\\ce{Cr2O7^2-}$"],
                    ["Half-reaction in acid", r"$\ce{MnO4- + 8H+ + 5e- -> Mn^2+ + 4H2O}$; $E^\circ = +1.52\ \text{V}$", r"$\ce{Cr2O7^2- + 14H+ + 6e- -> 2Cr^3+ + 7H2O}$; $E^\circ = +1.33\ \text{V}$"],
                    ["Product in acid", "Colourless $\\ce{Mn^2+}$", "Green $\\ce{Cr^3+}$"],
                    ["Principal uses", "Antiseptic, oxidant, volumetric analysis", "Primary standard, tanning, oxidant"],
                ], "cap": r"Both are $d^0$ oxo ions, so their colour is not from d–d transitions: it comes from charge transfer from oxygen to the metal. Acidified permanganate is the stronger oxidant."},
                {"t": "ex", "title": "Permanganate and iron(II) — a titration calculation", "q": r"$25.0\ \text{mL}$ of $0.100\ \text{M}$ $\ce{KMnO4}$ solution is just enough to oxidise all the $\ce{Fe^2+}$ in $50.0\ \text{mL}$ of acidified iron(II) sulfate solution. Find (a) the moles of $\ce{Fe^2+}$, (b) the molarity of the iron(II) sulfate, and (c) the mass of $\ce{FeSO4}$ ($M = 152\ \text{g mol}^{-1}$) in the sample.", "steps": [
                    {"h": r"<b>Permanganate used:</b> $n(\ce{KMnO4}) = 0.100 \times 0.0250 = 2.50 \times 10^{-3}\ \text{mol}$."},
                    {"h": r"<b>Mole ratio:</b> $\ce{MnO4- : Fe^2+} = 1 : 5$, so $n(\ce{Fe^2+}) = 5 \times 2.50 \times 10^{-3} = 1.25 \times 10^{-2}\ \text{mol}$."},
                    {"h": r"<b>Molarity of $\ce{FeSO4}$:</b> $c = 0.0125 / 0.0500 = 0.250\ \text{M}$."},
                    {"h": r"<b>Mass of $\ce{FeSO4}$:</b> $m = 0.0125 \times 152 = 1.90\ \text{g}$."},
                ], "ans": r"(a) $1.25 \times 10^{-2}\ \text{mol}$; (b) $0.250\ \text{M}$; (c) $1.90\ \text{g}$ of $\ce{FeSO4}$."},
                {"t": "key", "title": "Why K2Cr2O7 is a primary standard but KMnO4 is not", "h": r"Potassium dichromate can be obtained pure, dried and weighed accurately, and it is stable in air, so it serves as a <b>primary standard</b>. Potassium permanganate is harder to purify, is slowly decomposed by light and reacts with traces of organic matter, so its solution must first be standardised against a known substance such as oxalic acid or Mohr’s salt. Both attack rubber, so their solutions are kept in glass-stoppered bottles."},
                {"t": "check", "q": r"In acidic medium, one mole of $\ce{KMnO4}$ oxidises how many moles of $\ce{C2O4^2-}$?", "opts": ["1", "2.5", "5", "10"], "ans": 1, "why": r"$\ce{MnO4-}$ takes 5 electrons; each oxalate ion loses 2 electrons ($\ce{C2O4^2- -> 2CO2 + 2e-}$). The ratio is 5 : 2, so one mole of permanganate oxidises $5/2 = 2.5$ mol of oxalate."},
            ],
        },
        {
            "id": "lanthanoids",
            "kicker": "4.4",
            "title": "The lanthanoids",
            "blocks": [
                {"t": "lead", "h": r"Scandium and yttrium, together with the <b>lanthanoids</b>, are called the rare earths. The lanthanoids are the fourteen elements from cerium (58) to lutetium (71) that follow lanthanum (57); their added electrons fill the seven 4f orbitals, giving the pattern $[\mathrm{Xe}]\,4f^{1-14}5d^{0-1}6s^2$. Because the 4f orbitals are buried beneath the filled $5s^2 5p^6$ shells, the +3 ion $\ce{Ln^3+}$, with configuration $[\mathrm{Xe}]\,4f^n$, dominates their chemistry."},
                {"t": "p", "h": r"The +3 state is usual, but +3 sometimes leaves a 4f configuration only one electron away from a half-filled or completely filled subshell, so a few other states appear. $\ce{Ce^4+}$ ($4f^0$) and $\ce{Tb^4+}$ ($4f^7$) are the important +4 ions, while $\ce{Eu^2+}$ ($4f^7$) and $\ce{Yb^2+}$ ($4f^{14}$) are the important +2 ions; smaller amounts of $\ce{Pr^4+}$ and $\ce{Sm^2+}$ are also known. This is why $\ce{Ce^4+}$ is a strong oxidising agent — it is eager to return to the stable +3 state — and why $\ce{Eu^2+}$ is unusually easy to form among the +2 lanthanoid ions."},
                {"t": "p", "h": r"Moving from La to Lu, the atomic and ionic radii decrease steadily: the <b>lanthanoid contraction</b>. Each step adds one proton to the nucleus and one 4f electron. The 4f orbitals are diffuse and shield the outer electrons poorly, so the growing nuclear charge pulls the outer shells in slightly at every step. The total contraction is small but real, about 17 pm from $\ce{La^3+}$ to $\ce{Lu^3+}$, and it has large consequences: 4d and 5d elements of the same group have almost identical radii (Zr and Hf, Nb and Ta), the basicity of the hydroxides falls from $\ce{La(OH)3}$ to $\ce{Lu(OH)3}$, and neighbouring lanthanoids are so similar that separating them is difficult."},
                {"t": "fig", "cap": r"Lanthanoid contraction. The ionic radius of $\ce{Ln^3+}$ falls smoothly from about 103 pm for $\ce{La^3+}$ to about 86 pm for $\ce{Lu^3+}$ as the 4f subshell fills. Poor shielding by 4f electrons leaves the increasing nuclear charge only partly screened.", "svg": r'''<svg class="fg" viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Graph of the ionic radius of trivalent lanthanoids against atomic number">
  <g class="g-grid">
    <line x1="90" y1="261" x2="590" y2="261"/><line x1="90" y1="215" x2="590" y2="215"/><line x1="90" y1="170" x2="590" y2="170"/><line x1="90" y1="125" x2="590" y2="125"/><line x1="90" y1="79" x2="590" y2="79"/>
  </g>
  <line x1="90" y1="270" x2="590" y2="270" class="thin"/>
  <line x1="90" y1="270" x2="90" y2="54" class="thin"/>
  <text x="82" y="265" text-anchor="end" class="lbl-s">85</text>
  <text x="82" y="220" text-anchor="end" class="lbl-s">90</text>
  <text x="82" y="175" text-anchor="end" class="lbl-s">95</text>
  <text x="82" y="130" text-anchor="end" class="lbl-s">100</text>
  <text x="82" y="84" text-anchor="end" class="lbl-s">105</text>
  <text x="38" y="170" text-anchor="middle" class="lbl" transform="rotate(-90 38 170)">ionic radius of Ln³⁺ (pm) →</text>
  <polyline points="100,97 135,106 170,134 205,140 240,152 275,163 310,173 345,181 380,194 415,204 450,214 485,224 520,234 555,244 590,251" fill="none" stroke="var(--accent)" stroke-width="3.2" stroke-linejoin="round" stroke-linecap="round"/>
  <g fill="var(--accent)">
    <circle cx="100" cy="97" r="4"/><circle cx="135" cy="106" r="4"/><circle cx="170" cy="134" r="4"/><circle cx="205" cy="140" r="4"/><circle cx="240" cy="152" r="4"/>
    <circle cx="275" cy="163" r="4"/><circle cx="310" cy="173" r="4"/><circle cx="345" cy="181" r="4"/><circle cx="380" cy="194" r="4"/><circle cx="415" cy="204" r="4"/>
    <circle cx="450" cy="214" r="4"/><circle cx="485" cy="224" r="4"/><circle cx="520" cy="234" r="4"/><circle cx="555" cy="244" r="4"/><circle cx="590" cy="251" r="4"/>
  </g>
  <text x="110" y="86" class="lbl-s">La³⁺: 103 pm</text>
  <text x="578" y="238" text-anchor="end" class="lbl-s">Lu³⁺: 86 pm</text>
  <text x="578" y="62" text-anchor="end" class="note">4f electrons shield the nucleus poorly,</text>
  <text x="578" y="82" text-anchor="end" class="note">so the radius falls steadily from La to Lu.</text>
  <text x="100" y="290" text-anchor="middle" class="lbl-s">La (57)</text>
  <text x="310" y="290" text-anchor="middle" class="lbl-s">Eu (63)</text>
  <text x="450" y="290" text-anchor="middle" class="lbl-s">Ho (67)</text>
  <text x="590" y="290" text-anchor="middle" class="lbl-s">Lu (71)</text>
  <text x="340" y="320" text-anchor="middle" class="lbl">atomic number, Z →</text>
</svg>'''},
                {"t": "p", "h": r"Many lanthanoid ions are coloured — $\ce{Pr^3+}$ green, $\ce{Nd^3+}$ violet, $\ce{Eu^3+}$ pink, $\ce{Er^3+}$ rose — because of f–f transitions. The bands are narrow and sharp, since the 4f electrons are shielded from their surroundings. $\ce{La^3+}$ ($4f^0$), $\ce{Lu^3+}$ ($4f^{14}$) and $\ce{Gd^3+}$ ($4f^7$, with all seven f electrons spinning the same way) are colourless or nearly so. All lanthanoid ions with unpaired f electrons are paramagnetic, though the magnetism is weaker than in d-block ions because the 4f electrons lie close to the nucleus. The metals are used as <b>misch metal</b> (about 95% lanthanoids with iron and cerium) in lighter flints and tracer bullets, in petroleum-cracking catalysts, in glass polishing, and as phosphors in lamps, television screens and LEDs (europium and terbium give the red and green)."},
                {"t": "table", "head": ["Property", "Lanthanoids", "Actinoids"], "rows": [
                    ["Series and configuration", r"Ce–Lu; $[\mathrm{Xe}]\,4f^{1-14}5d^{0-1}6s^2$", r"Th–Lr; $[\mathrm{Rn}]\,5f^{1-14}6d^{0-2}7s^2$"],
                    ["Oxidation states", "+3 dominant; +2 (Eu, Yb) and +4 (Ce, Tb) as exceptions", "+3 common towards the end, but +4 to +7 are shown by early members"],
                    ["Electron shell", "4f buried, strongly shielded", "5f more extended and less shielded"],
                    ["Colour", "Many pale, sharp f–f bands", "More intense and broader absorption bands"],
                    ["Radioactivity", "Only promethium (and later artificial ones) radioactive", "Every actinoid is radioactive"],
                    ["Complex formation", "Weak complexes", "Stronger, more numerous complexes"],
                ], "cap": r"Lanthanoids and actinoids side by side. Because 5f orbitals are less shielded than 4f, the actinoids show a wider range of oxidation states and more complex chemistry."},
                {"t": "ex", "title": "Why Zr and Hf are twins", "q": r"Zr (Z = 40) is $[\mathrm{Kr}]\,4d^2 5s^2$ and Hf (Z = 72) is $[\mathrm{Xe}]\,4f^{14}5d^2 6s^2$. Explain why $\ce{Zr^4+}$ (79 pm) and $\ce{Hf^4+}$ (76 pm) have almost the same radius and nearly identical chemistry, even though Hf lies a whole period below Zr.", "steps": [
                    {"h": r"<b>Same outer configuration:</b> both atoms have two d and two s electrons outside a noble-gas core, so both form +4 ions: $\ce{Zr^4+}$ is $4d^0$ and $\ce{Hf^4+}$ is $5d^0$."},
                    {"h": r"<b>The expected increase is cancelled:</b> Hf follows the fourteen lanthanoids, in which fourteen 4f electrons have filled an inner shell. Their poor shielding lets the 5d and 6s orbitals of Hf be pulled in — the lanthanoid contraction."},
                    {"h": r"<b>Consequence:</b> the added 5d shell would normally make Hf larger, but the contraction removes almost the whole difference, leaving radii of 79 pm and 76 pm and very similar chemical behaviour. This is why Zr and Hf are always found together in nature and are separated only with difficulty."},
                ], "ans": r"The lanthanoid contraction cancels the expected size increase from Zr to Hf, so the two have almost equal radii and nearly identical chemistry."},
                {"t": "check", "q": "Which pair of lanthanoid ions is most likely to show the +4 oxidation state?", "opts": ["Eu and Yb", "Ce and Tb", "La and Lu", "Pm and Sm"], "ans": 1, "why": r"$\ce{Ce^4+}$ is $4f^0$ and $\ce{Tb^4+}$ is $4f^7$ (half-filled), both relatively stable. Eu and Yb prefer +2 ($4f^7$, $4f^{14}$), while La and Lu are already +3 with $4f^0$ and $4f^{14}$."},
                {"t": "recall", "q": "Why is Eu2+ more stable than other lanthanoid +2 ions?", "a": r"Eu2+ has the configuration $[\mathrm{Xe}]\,4f^7$, a half-filled f subshell with extra exchange stability. Most other lanthanoid ions prefer +3; losing the third electron from Eu would cost the half-filled arrangement."},
            ],
        },
        {
            "id": "actinoids",
            "kicker": "4.5",
            "title": "The actinoids and the place of the f-block",
            "blocks": [
                {"t": "lead", "h": r"The last row of the f-block is radioactive from end to end. The <b>actinoids</b> run from thorium (90) to lawrencium (103) after actinium (89), and their electrons fill the 5f orbitals: $[\mathrm{Rn}]\,5f^{1-14}6d^{0-2}7s^2$. Only thorium and uranium occur in appreciable amounts in nature (in monazite and pitchblende); most of the others are made artificially by nuclear reactions. Because every isotope of every actinoid is radioactive, they are handled with great care and are studied mainly for their nuclear properties."},
                {"t": "p", "h": r"Compared with the lanthanoids, the 5f orbitals are larger and more extended, so they are shielded less effectively and take part more readily in bonding. The consequences are clear: a wider range of oxidation states, stronger complex formation, more intense colour, and greater chemical reactivity. Thorium is almost always +4 ($\ce{ThO2}$), protactinium shows +5, and uranium shows +6 in the uranyl ion $\ce{UO2^2+}$ as well as +3, +4 and +5. Neptunium and plutonium also display several states between +3 and +6, while the +3 state becomes steadily more important towards the end of the series."},
                {"t": "fig", "cap": r"Where the f electrons live. In a lanthanoid the 4f shell lies deep inside the filled $5s^2 5p^6$ outer shells and is well shielded, so the chemistry is dominated by +3. In an actinoid the more extended 5f shell sits closer to the outer electrons and is less shielded, making the 5f electrons available for bonding and widening the range of oxidation states.", "svg": r'''<svg class="fg" viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Comparison of a buried 4f shell in lanthanoids and a more exposed 5f shell in actinoids">
  <rect x="24" y="24" width="284" height="264" rx="16" class="paper"/>
  <rect x="332" y="24" width="284" height="264" rx="16" class="paper"/>
  <text x="166" y="50" text-anchor="middle" class="lbl">Lanthanoid: 4f buried</text>
  <text x="474" y="50" text-anchor="middle" class="lbl">Actinoid: 5f exposed</text>
  <circle cx="166" cy="158" r="72" class="soft"/>
  <circle cx="166" cy="158" r="52" class="paper"/>
  <circle cx="166" cy="158" r="23" class="hi"/>
  <text x="166" y="163" text-anchor="middle" class="lbl">4f</text>
  <circle cx="166" cy="158" r="5" fill="currentColor"/>
  <circle cx="474" cy="158" r="72" class="soft"/>
  <circle cx="474" cy="158" r="54" class="paper"/>
  <circle cx="474" cy="158" r="38" class="accfill"/>
  <text x="474" y="163" text-anchor="middle" class="lbl">5f</text>
  <circle cx="474" cy="158" r="5" fill="currentColor"/>
  <text x="166" y="253" text-anchor="middle" class="lbl-s">4f sits inside 5s² 5p⁶</text>
  <text x="166" y="273" text-anchor="middle" class="note">well shielded, tightly held</text>
  <text x="474" y="253" text-anchor="middle" class="lbl-s">5f reaches towards the edge</text>
  <text x="474" y="273" text-anchor="middle" class="note">less shielded, more available for bonding</text>
  <text x="320" y="318" text-anchor="middle" class="note">Result: lanthanoids mainly +3; actinoids range from +3 to +7 and form stronger complexes.</text>
</svg>'''},
                {"t": "p", "h": r"Uranium and plutonium are the great nuclear fuels, used in reactors and weapons; thorium is a potential reactor fuel and was once used in gas mantles; americium-241 is the alpha emitter in many smoke detectors. In the laboratory, actinoid compounds are used as catalysts and as sources of radioactive tracers. Handling them demands strict safety, since they are radioactive and toxic."},
                {"t": "p", "h": r"Why are the f-block elements kept in a separate strip at the bottom? Placing fourteen columns of lanthanoids and fourteen of actinoids into the main body would stretch the periodic table to thirty-two columns and hide the regularities of the s-, p- and d-blocks. Parked below, the two rows make the point visually: these are the <b>inner transition elements</b>, filling the 4f and 5f orbitals inside the outer shells. Within each row the outermost configuration stays the same and only the number of buried f electrons changes, which explains the close similarity of neighbours. The f-block also marks where the d-block resumes: after lutetium ($4f^{14}5d^1 6s^2$) comes hafnium ($4f^{14}5d^2 6s^2$), and after lawrencium ($5f^{14}6d^1 7s^2$) the 6d series continues."},
                {"t": "key", "title": "Four sentences that separate the two series", "h": r"Lanthanoids fill <b>4f</b> and are mostly stable, colourless or pale, and +3; actinoids fill <b>5f</b>, are all radioactive, more colourful and more strongly complexing, with oxidation states up to +7. In both, the f electrons lie inside the outer shell — that is why the series are called <b>inner transition</b> elements."},
                {"t": "steps", "items": [
                    {"h": r"<b>Identify the block:</b> an element with a partly filled (n−1)d subshell or an f subshell is a d- or f-block element."},
                    {"h": r"<b>Count the valence electrons:</b> for d-block atoms, $ns + (n-1)d$ electrons set the group number."},
                    {"h": r"<b>Write the ion:</b> remove ns electrons first, then (n−1)d electrons as needed to reach the stated charge."},
                    {"h": r"<b>Check the d count:</b> a partly filled d subshell means a transition ion; $d^0$ and $d^{10}$ are not."},
                    {"h": r"<b>Read the properties:</b> unpaired d electrons give paramagnetism and colour; high oxidation states give oxidising oxo ions such as $\ce{MnO4-}$ and $\ce{Cr2O7^2-}$."},
                ]},
                {"t": "recall", "q": "Why does cerium form both +3 and +4 ions while lanthanum forms only +3?", "a": r"La3+ is $[\mathrm{Xe}]\,4f^0$ and has no accessible fourth electron at ordinary energies. Ce3+ is $4f^1$; losing that single 4f electron gives Ce4+, $[\mathrm{Xe}]\,4f^0$, which is relatively stable, so Ce4+ exists and acts as an oxidising agent."},
            ],
        },
    ],
    "recap": [
        {"term": "Positions and configurations", "text": r"d-block: groups 3–12, $(n-1)d^{1-10}ns^{1-2}$; Cr is $3d^5 4s^1$ and Cu is $3d^{10}4s^1$ because half-filled and full d subshells are extra stable. f-block: lanthanoids fill 4f, actinoids fill 5f."},
        {"term": "Transition element", "text": "One with a partly filled d subshell in its atom or a common ion. Zn is excluded ($3d^{10}$ in both Zn and Zn2+); Cu is included because Cu2+ is $3d^9$."},
        {"term": "General trends", "text": "High enthalpy of atomisation and melting points (peak mid-series), radii fall across 3d, ionisation enthalpies rise irregularly, variable oxidation states (Mn +7 maximum), colour from d–d transitions, paramagnetism from unpaired d electrons."},
        {"term": "Spin-only moment", "text": r"$\mu = \sqrt{n(n+2)}$ BM, with $n$ unpaired electrons: 1 → 1.73, 2 → 2.83, 3 → 3.87, 4 → 4.90, 5 → 5.92 BM. $d^0$ and $d^{10}$ ions are diamagnetic."},
        {"term": "KMnO4 and K2Cr2O7", "text": r"From MnO2 via manganate; from chromite via chromate. In acid, $\ce{MnO4-}$ takes 5 e− to colourless $\ce{Mn^2+}$ ($E^\circ = +1.52$ V) and $\ce{Cr2O7^2-}$ takes 6 e− to green $\ce{Cr^3+}$ ($+1.33$ V). $\ce{2CrO4^2- + 2H+ <=> Cr2O7^2- + H2O}$: yellow in alkali, orange in acid."},
        {"term": "Lanthanoids and actinoids", "text": r"Lanthanoid contraction: poor 4f shielding pulls the outer shells in, so Zr ≈ Hf and basicity falls across the series. Ln3+ dominates (+2 Eu, Yb; +4 Ce, Tb). Actinoids are all radioactive, 5f is more exposed, oxidation states range from +3 to +7."},
    ],
    "bank": {
        "mcq": [
            {"q": "The ground-state electronic configuration of chromium (Z = 24) is:", "opts": [r"$[\mathrm{Ar}]\,3d^4 4s^2$", r"$[\mathrm{Ar}]\,3d^5 4s^1$", r"$[\mathrm{Ar}]\,3d^6$", r"$[\mathrm{Ar}]\,3d^3 4s^2 4p^1$"], "ans": 1, "why": r"One 4s electron moves into 3d to give the half-filled $3d^5 4s^1$ arrangement, which has extra exchange stability; the 3d and 4s levels are close in energy, so the promotion is favourable."},
            {"q": r"In acidic medium, one mole of $\ce{K2Cr2O7}$ oxidises how many moles of $\ce{I-}$ to $\ce{I2}$?", "opts": ["2", "3", "6", "7"], "ans": 2, "why": r"$\ce{Cr2O7^2- + 14H+ + 6e- -> 2Cr^3+ + 7H2O}$ and $\ce{2I- -> I2 + 2e-}$. One mole of dichromate takes 6 mol of electrons, so it oxidises 6 mol of $\ce{I-}$ to 3 mol of $\ce{I2}$."},
            {"q": "Which of the following 3d-series metals has the highest melting point?", "opts": ["Chromium", "Manganese", "Iron", "Zinc"], "ans": 0, "why": "Melting point follows the strength of metallic bonding, which peaks near the middle of the series where many unpaired d electrons are available. Chromium melts near 2180 K, above iron (about 1811 K) and manganese (about 1519 K); zinc, with a filled 3d shell, melts lowest (about 693 K)."},
            {"q": r"$\ce{Ce^4+}$ acts as a good oxidising agent because it attains the configuration:", "opts": [r"$4f^1$", r"$4f^7$", r"$4f^{10}$", r"$4f^0$"], "ans": 3, "why": r"$\ce{Ce^4+}$ is $[\mathrm{Xe}]\,4f^0$ (a noble-gas core) and the next state, $\ce{Ce^3+}$ ($4f^1$), is the normal lanthanoid state. Gaining one electron therefore gives a stable $4f^1$ ion, making $\ce{Ce^4+}$ a strong oxidant."},
            {"q": r"When ethanol is warmed with acidified $\ce{K2Cr2O7}$, the orange solution turns green because:", "opts": ["Cr(VI) is reduced to Cr(III)", "Cr(III) is oxidised to Cr(VI)", "chromate is converted into dichromate", "ethanol is reduced to ethane"], "ans": 0, "why": r"Ethanol is oxidised (to ethanal, and with excess dichromate to ethanoic acid) while orange $\ce{Cr2O7^2-}$ (Cr, +6) is reduced to green $\ce{Cr^3+}$ (+3)."},
        ],
        "ar": [
            {"assertion": "Zinc is not regarded as a transition element.", "reason": "Both the zinc atom and the Zn2+ ion have a completely filled 3d subshell.", "ans": 0, "why": r"Zn is $3d^{10}4s^2$ and $\ce{Zn^2+}$ is $3d^{10}$; neither has a partly filled d subshell, so zinc fails the definition. The reason correctly explains the assertion."},
            {"assertion": "Transition metals and many of their compounds are coloured.", "reason": "Transition metals have very high enthalpies of atomisation.", "ans": 1, "why": "Both statements are true, but high enthalpy of atomisation reflects strong metallic bonding and is unrelated to colour. Colour arises from d–d transitions when partly filled d orbitals are split by ligands."},
        ],
        "vsa": [
            {"q": "Why does zinc exhibit only the +2 oxidation state in its compounds?", "a": r"Zinc is $[\mathrm{Ar}]\,3d^{10}4s^2$. Loss of the two 4s electrons gives $\ce{Zn^2+}$ with a completely filled, very stable $3d^{10}$ shell. Removing a third electron would mean breaking into this stable inner d subshell and requires a very large ionisation enthalpy, so only +2 is shown."},
            {"q": r"Write the electronic configuration of $\ce{Gd^3+}$ (Z = 64) and state the number of unpaired electrons in it.", "a": r"Gd is $[\mathrm{Xe}]\,4f^7 5d^1 6s^2$; removing the two 6s and one 5d electron gives $\ce{Gd^3+}$ = $[\mathrm{Xe}]\,4f^7$. It has <b>seven</b> unpaired electrons (one in each 4f orbital, all spins parallel), a half-filled shell of extra stability, and its spin-only moment would be $\sqrt{7 \times 9} = 7.94\ \text{BM}$."},
            {"q": r"Using the data $E^\circ(\ce{Mn^3+/Mn^2+}) = +1.51\ \text{V}$ and $E^\circ(\ce{Cr^3+/Cr^2+}) = -0.41\ \text{V}$, explain why $\ce{Mn^3+}$ is a strong oxidising agent while $\ce{Cr^2+}$ is a reducing agent.", "a": r"$\ce{Mn^2+}$ is $3d^5$ (half-filled, stable), whereas $\ce{Mn^3+}$ is $3d^4$. Gaining an electron to reach the stable $d^5$ state is strongly favoured, so $\ce{Mn^3+}$ is easily reduced to $\ce{Mn^2+}$ and is a strong oxidant. For chromium the stable ion is $\ce{Cr^3+}$ ($3d^3$, half-filled); $\ce{Cr^2+}$ ($3d^4$) readily loses an electron to become $\ce{Cr^3+}$, so it is a reducing agent, and the negative $E^\circ$ shows that $\ce{Cr^3+}$ is not easily reduced."},
        ],
        "sa": [
            {"q": "Explain why transition elements show variable oxidation states. Why does the +2 oxidation state become more common towards the end of the 3d series?", "a": r"The (n−1)d and ns orbitals are close in energy, so electrons from both can be removed or shared, and several intermediate oxidation states are energetically accessible. Early members of the 3d series have relatively low successive ionisation enthalpies and can use many d electrons, giving states up to +7 at manganese. After the two ns electrons are lost, however, the remaining d electrons experience a larger effective nuclear charge, and towards the end of the series (Fe to Zn) the third and fourth ionisation enthalpies are high. The elements therefore prefer to lose only the two 4s electrons (and in some cases the 4s plus one d electron), so +2 is the most common state for the later members, and zinc shows only +2."},
            {"q": r"Describe the preparation of potassium permanganate from pyrolusite ($\ce{MnO2}$). Write the balanced equations for the two stages and explain why acidification of manganate gives permanganate.", "a": r"(1) Powdered $\ce{MnO2}$ is fused with KOH in air (or with $\ce{KNO3}$): $\ce{2MnO2 + 4KOH + O2 -> 2K2MnO4 + 2H2O}$, giving green potassium manganate. (2) Manganate is oxidised to permanganate; in acidic or neutral solution the unstable Mn(VI) disproportionates: $\ce{3MnO4^2- + 4H+ -> 2MnO4- + MnO2 + 2H2O}$. Mn(+6) goes partly up to Mn(+7) and partly down to Mn(+4) as $\ce{MnO2}$. Industrially the oxidation is carried out electrolytically in alkaline solution so that all the manganate becomes permanganate. Acidifying the manganate makes the disproportionation favourable, because $\ce{MnO4-}$ is stable in acid while $\ce{MnO4^2-}$ is stable only in alkali."},
            {"q": "Account for the following: (a) Transition elements form a large number of complexes. (b) The enthalpies of atomisation of transition metals are high. (c) Zinc has the lowest melting point in the 3d series.", "a": r"(a) Transition metal ions are small and highly charged, have vacant d orbitals of suitable energy to accept lone pairs, and show variable oxidation states; ligands such as $\ce{NH3}$, $\ce{CN-}$ and $\ce{H2O}$ therefore form coordinate bonds readily, giving many complexes. (b) Both (n−1)d and ns electrons take part in metallic bonding, so the atoms are held together by many delocalised electrons; breaking one mole of the solid into separate atoms therefore requires a large enthalpy. (c) In zinc the $3d^{10}$ subshell is complete and does not take part in metallic bonding; only the two 4s electrons are available, giving weaker interatomic attractions, a lower enthalpy of atomisation and a melting point of only about 693 K."},
        ],
        "la": [
            {"q": r"(a) Describe the structures of $\ce{MnO4-}$ and $\ce{Cr2O7^2-}$. (b) Write balanced ionic equations for the oxidation of $\ce{Fe^2+}$ by acidified $\ce{KMnO4}$ and by acidified $\ce{K2Cr2O7}$. (c) Why is $\ce{K2Cr2O7}$ preferred as a primary standard in volumetric analysis while $\ce{KMnO4}$ is not?", "a": r"(a) $\ce{MnO4-}$ is tetrahedral: one Mn atom at the centre bonded to four O atoms, with Mn in +7 (3d0). $\ce{Cr2O7^2-}$ consists of two tetrahedra sharing one corner oxygen atom, giving a bent Cr–O–Cr bridge with Cr in +6 (3d0). (b) $\ce{MnO4- + 8H+ + 5Fe^2+ -> Mn^2+ + 5Fe^3+ + 4H2O}$; $\ce{Cr2O7^2- + 14H+ + 6Fe^2+ -> 2Cr^3+ + 6Fe^3+ + 7H2O}$. (c) Potassium dichromate is obtained pure, can be dried without decomposition and is stable in air, so an accurately weighed sample gives a solution of exactly known concentration. Potassium permanganate is difficult to obtain pure, is slowly decomposed by light and oxidises traces of organic matter, so its solution must be standardised against a known primary standard such as oxalic acid or Mohr’s salt."},
            {"q": r"(a) What is lanthanoid contraction? Give its cause and two consequences. (b) Why is $\ce{Ce^4+}$ a strong oxidising agent? (c) Compare the lanthanoids and actinoids with respect to oxidation states and radioactivity.", "a": r"(a) Lanthanoid contraction is the steady decrease in atomic and ionic radii from La to Lu. Cause: each step adds a proton and a 4f electron, but the diffuse 4f electrons shield the outer electrons poorly, so the growing nuclear charge pulls the outer shells closer. Consequences: (i) elements of the 4d and 5d series in the same group have almost the same radii (Zr and Hf, Nb and Ta); (ii) the basicity of the hydroxides decreases from $\ce{La(OH)3}$ to $\ce{Lu(OH)3}$; the contraction also makes the lanthanoids hard to separate. (b) $\ce{Ce^4+}$ is $4f^0$; it readily accepts an electron to form the more stable $\ce{Ce^3+}$ ($4f^1$), so it is a strong oxidising agent. (c) Lanthanoids are dominated by +3, with only a few +2 (Eu, Yb) and +4 (Ce, Tb) states; actinoids show a wider range from +3 to +7, with high states common early in the series and +3 becoming most stable towards the end. Only promethium (and artificial elements) among the lanthanoids is radioactive, whereas every actinoid is radioactive."},
        ],
        "cb": [
            {"title": "Two strong oxidants in the laboratory", "intro": r"$\ce{KMnO4}$ (deep purple) and $\ce{K2Cr2O7}$ (orange) are both used as oxidants in acidic solution. Their half-reactions are $\ce{MnO4- + 8H+ + 5e- -> Mn^2+ + 4H2O}$ ($E^\circ = +1.52\ \text{V}$) and $\ce{Cr2O7^2- + 14H+ + 6e- -> 2Cr^3+ + 7H2O}$ ($E^\circ = +1.33\ \text{V}$).", "parts": [
                {"q": r"Write the balanced ionic equation for the oxidation of $\ce{Fe^2+}$ by acidified $\ce{KMnO4}$ and describe the colour change observed during the titration.", "a": r"$\ce{MnO4- + 8H+ + 5Fe^2+ -> Mn^2+ + 5Fe^3+ + 4H2O}$. The deep purple colour of permanganate disappears as it is added to the iron(II) solution; at the end point the first lasting faint pink tint shows that all the $\ce{Fe^2+}$ has been used. (The solution becomes pale yellow from $\ce{Fe^3+}$.)", "m": 2},
                {"q": r"$25.0\ \text{mL}$ of $0.0200\ \text{M}$ $\ce{K2Cr2O7}$ is added to an excess of acidified KI. Calculate the number of moles of $\ce{I2}$ liberated.", "a": r"Moles of dichromate $= 0.0250 \times 0.0200 = 5.00 \times 10^{-4}\ \text{mol}$. From $\ce{Cr2O7^2- + 14H+ + 6I- -> 2Cr^3+ + 3I2 + 7H2O}$, one mole of dichromate liberates 3 mol of $\ce{I2}$. So $n(\ce{I2}) = 3 \times 5.00 \times 10^{-4} = 1.50 \times 10^{-3}\ \text{mol}$.", "m": 1},
                {"q": "Why does adding sodium hydroxide solution to acidified potassium dichromate change its colour from orange to yellow?", "a": r"The hydroxide neutralises the acid, lowering $[\ce{H+}]$. By Le Chatelier’s principle the equilibrium $\ce{2CrO4^2- + 2H+ <=> Cr2O7^2- + H2O}$ shifts to the left, converting orange dichromate into yellow chromate: $\ce{Cr2O7^2- + 2OH- -> 2CrO4^2- + H2O}$.", "m": 1},
            ]},
        ],
    },
}


from content.chapters.deep.c04 import EXTRA as _AUTO_EXTRA

CHAPTER["sections"].extend(_AUTO_EXTRA)
