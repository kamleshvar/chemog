CHAPTER = {
    "slug": "electrochemistry",
    "number": 2,
    "unit_label": "Unit II",
    "title": "Electrochemistry",
    "marks": 9,
    "minutes": 18,
    "accent": "#0b8f7a",
    "tagline": "A strip of zinc, a strip of copper and a salt bridge can push electrons through a wire — and the same quiet electron traffic lights cities, moves cars and slowly eats iron.",
    "emblem": r'''
<svg viewBox="0 0 240 240" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="A beaker cell with two electrodes wired to a glowing bulb">
  <circle cx="120" cy="122" r="104" fill="rgba(255,255,255,0.10)" stroke="rgba(255,255,255,0.55)" stroke-width="2" stroke-dasharray="4 8"/>
  <path d="M68 134 H172 V178 a12 12 0 0 1 -12 12 H80 a12 12 0 0 1 -12 -12 Z" fill="#e6ff4d" opacity="0.92"/>
  <path d="M62 96 V178 a16 16 0 0 0 16 16 H162 a16 16 0 0 0 16 -16 V96" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M54 96 H186" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round"/>
  <rect x="92" y="66" width="11" height="108" rx="4" fill="#fff"/>
  <rect x="137" y="66" width="11" height="108" rx="4" fill="#fff"/>
  <path d="M97.5 66 V44 H104" fill="none" stroke="#fff" stroke-width="4.5" stroke-linecap="round"/>
  <path d="M136 44 H142.5 V66" fill="none" stroke="#fff" stroke-width="4.5" stroke-linecap="round"/>
  <circle cx="120" cy="44" r="17" fill="#e6ff4d" stroke="#fff" stroke-width="3"/>
  <path d="M122 32 l-8 13 h6 l-2 11 9 -14 h-6 z" fill="#0f1b2d"/>
  <g fill="#fff" opacity="0.9">
    <circle cx="80" cy="154" r="4"/><circle cx="112" cy="166" r="3.4"/><circle cx="128" cy="152" r="3.8"/><circle cx="158" cy="160" r="4"/><circle cx="150" cy="176" r="2.8"/>
  </g>
  <g fill="none" stroke="rgba(15,27,45,0.35)" stroke-width="3" stroke-linecap="round">
    <path d="M80 138 v10"/><path d="M160 136 v10"/>
  </g>
  <path d="M196 34 l4 9 9 4 -9 4 -4 9 -4 -9 -9 -4 9 -4 z" fill="#e6ff4d"/>
  <path d="M38 50 l3 6 6 3 -6 3 -3 6 -3 -6 -6 -3 6 -3 z" fill="rgba(255,255,255,0.8)"/>
</svg>''',
    "hook": [
        "Drop a copper coin into a colourless solution of silver nitrate and within minutes it wears a fuzzy grey coat while the liquid around it turns blue. No flame, no battery, no spark — just two metals and a liquid, yet electrons are leaping from copper atoms to silver ions. Catch that electron traffic in a wire instead, and it can light a bulb.",
        "Every battery in your life — the dry cell in a torch, the lead-acid lump under a car bonnet, the cell in a phone — is a controlled version of the same traffic. Rust is the same traffic running wild. Electrochemistry is how we measure that flow in volts, steer it with electrodes, and put it to work.",
    ],
    "objectives": [
        "describe the working of a galvanic cell and write cell notation for the Daniell cell",
        "use standard electrode potentials and the electrochemical series to predict the direction of redox reactions",
        "derive and apply the Nernst equation to find cell potentials at non-standard concentrations and at equilibrium",
        "relate cell potential to Gibbs energy change and the equilibrium constant",
        "explain conduction in electrolytes, Kohlrausch’s law, the working of batteries and fuel cells, and the electrochemistry of rusting",
    ],
    "sections": [
        {
            "id": "galvanic-cells",
            "kicker": "2.1",
            "title": "Electrochemical cells and the Daniell cell",
            "blocks": [
                {"t": "p", "h": r"A redox reaction can be turned into a source of electricity if its two halves are kept apart. In the <b>Daniell cell</b>, zinc atoms give up electrons to form $\ce{Zn^2+}$ ions in one beaker, while $\ce{Cu^2+}$ ions accept electrons and settle as copper atoms in another. The electrons cannot jump directly from zinc to copper ions; they are forced to travel through an external wire, and that stream of electrons is an electric current. An <b>electrochemical (galvanic) cell</b> is any device that converts the chemical energy of a spontaneous redox reaction into electrical energy."},
                {"t": "fig", "cap": r"The Daniell cell. Zinc atoms leave electrons on the zinc strip and dissolve as $\ce{Zn^2+}$ (anode, negative). The electrons travel through the external wire to the copper strip, where $\ce{Cu^2+}$ ions are reduced to copper atoms (cathode, positive). The salt bridge completes the circuit by carrying ions, not electrons.", "svg": r'''<svg class="fg" viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Labelled diagram of a Daniell cell with zinc and copper electrodes, a voltmeter, and a salt bridge">
  <!-- beakers -->
  <path d="M48 140 V280 a16 16 0 0 0 16 16 H252 a16 16 0 0 0 16 -16 V140" class="line"/>
  <path d="M372 140 V280 a16 16 0 0 0 16 16 H576 a16 16 0 0 0 16 -16 V140" class="line"/>
  <!-- liquids -->
  <path d="M52 176 H264 V280 a12 12 0 0 1 -12 12 H64 a12 12 0 0 1 -12 -12 Z" fill="var(--sheet-2)"/>
  <path d="M376 176 H588 V280 a12 12 0 0 1 -12 12 H388 a12 12 0 0 1 -12 -12 Z" fill="var(--accent)" opacity="0.22"/>
  <line x1="52" y1="176" x2="264" y2="176" class="dash" opacity="0.5"/>
  <line x1="376" y1="176" x2="588" y2="176" class="dash" opacity="0.5"/>
  <!-- salt bridge -->
  <path d="M204 212 V128 a12 12 0 0 1 12 -12 H406 a12 12 0 0 1 12 12 V212 h-16 V130 H220 V212 Z" fill="#fff" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/>
  <text x="62" y="122" class="lbl-s">salt bridge</text>
  <line x1="140" y1="118" x2="202" y2="118" class="thin" opacity="0.7"/>
  <!-- electrodes -->
  <rect x="128" y="96" width="28" height="182" rx="4" class="paper"/>
  <rect x="456" y="96" width="28" height="182" rx="4" class="paper"/>
  <text x="142" y="196" text-anchor="middle" class="lbl">Zn</text>
  <text x="470" y="196" text-anchor="middle" class="lbl">Cu</text>
  <!-- wire and meter -->
  <path d="M142 96 V44 H284" class="line"/>
  <path d="M328 44 H470 V96" class="line"/>
  <circle cx="306" cy="44" r="22" class="paper"/>
  <text x="306" y="51" text-anchor="middle" class="big">V</text>
  <!-- electron arrow -->
  <path d="M186 88 H424" fill="none" stroke="var(--accent)" stroke-width="3.2" stroke-linecap="round"/>
  <path d="M424 80 l14 8 -14 8" fill="none" stroke="var(--accent)" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>
  <text x="228" y="81" class="lbl" style="fill:var(--accent)">e⁻</text>
  <!-- solution labels -->
  <text x="60" y="262" class="lbl-s">ZnSO₄(aq)</text>
  <text x="504" y="262" class="lbl-s">CuSO₄(aq)</text>
  <!-- bottom labels -->
  <text x="158" y="324" text-anchor="middle" class="lbl-s">Zn: anode (−), oxidation</text>
  <text x="480" y="324" text-anchor="middle" class="lbl-s">Cu: cathode (+), reduction</text>
</svg>'''},
                {"t": "p", "h": r"By convention the electrode where <b>oxidation</b> occurs is the <b>anode</b> and the one where <b>reduction</b> occurs is the <b>cathode</b>. In a galvanic cell the anode is the negative terminal and the cathode the positive terminal; electrons flow from anode to cathode in the outside circuit. A cell is written as $\ce{Zn(s) | Zn^2+(aq) || Cu^2+(aq) | Cu(s)}$: a single bar separates a phase boundary, the double bar marks the salt bridge, and the anode is written on the left."},
                {"t": "formula", "tex": r"E^{\circ}_{\text{cell}} = E^{\circ}_{\text{cathode}} - E^{\circ}_{\text{anode}} = E^{\circ}_{\text{right}} - E^{\circ}_{\text{left}}", "note": r"The <b>EMF</b> (cell potential) is the difference between the reduction potentials of the cathode and the anode. A positive $E_{\text{cell}}$ means the cell reaction as written is spontaneous."},
                {"t": "key", "title": "What a salt bridge does — and does not do", "h": r"It contains an inert electrolyte such as agar-agar gel soaked in KCl or $\ce{KNO3}$. It completes the circuit by letting ions migrate (anions towards the anode, cations towards the cathode), so both beakers stay electrically neutral. Without it, charge would pile up and the current would stop within a fraction of a second. It does <b>not</b> carry electrons and it does <b>not</b> let the two solutions mix."},
                {"t": "p", "h": r"To compare electrodes we need a zero mark. The <b>standard hydrogen electrode (SHE)</b> supplies it: a platinum plate coated with finely divided platinum, dipped in 1 M $\ce{H+}$ and bathed in hydrogen gas at 1 bar and 298 K. By convention its electrode potential is exactly $0.00\ \text{V}$. The <b>standard electrode potential</b> $E^\circ$ of any half-cell is the potential of that half-cell (as a reduction) relative to the SHE, with all ions at 1 M, gases at 1 bar and the temperature at 298 K."},
                {"t": "table", "head": ["Half-reaction (reduction)", r"$E^\circ$ / V", "Inference"], "rows": [
                    [r"$\ce{F2(g) + 2e- -> 2F-(aq)}$", "+2.87", "F₂ is the strongest oxidising agent"],
                    [r"$\ce{Cl2(g) + 2e- -> 2Cl-(aq)}$", "+1.36", "Cl₂ oxidises bromide, iodide"],
                    [r"$\ce{Ag+(aq) + e- -> Ag(s)}$", "+0.80", "Ag⁺ reduced by Cu, Zn"],
                    [r"$\ce{Cu^2+(aq) + 2e- -> Cu(s)}$", "+0.34", "Cu does not reduce Zn²⁺"],
                    [r"$\ce{2H+(aq) + 2e- -> H2(g)}$", "0.00", "Reference electrode (SHE)"],
                    [r"$\ce{Fe^2+(aq) + 2e- -> Fe(s)}$", "−0.44", "Fe dissolves in dilute acids"],
                    [r"$\ce{Zn^2+(aq) + 2e- -> Zn(s)}$", "−0.76", "Zn is a stronger reducing agent than Fe"],
                    [r"$\ce{Al^3+(aq) + 3e- -> Al(s)}$", "−1.66", "Al is easily oxidised"],
                    [r"$\ce{Li+(aq) + e- -> Li(s)}$", "−3.04", "Li is the strongest reducing agent"],
                ], "cap": "Selected standard electrode potentials at 298 K. The table is an <em>electrochemical series</em>: moving down, the species on the left becomes a weaker oxidising agent and the metal on the right a stronger reducing agent."},
                {"t": "p", "h": r"The series makes predictions almost mechanical. A species higher in the table (more positive $E^\circ$) can oxidise one lower down (more negative $E^\circ$). Copper sits above hydrogen, so copper does not release $\ce{H2}$ from dilute acids; zinc sits below hydrogen, so it does. And any cell built from two half-cells has $\Delta G^\circ = -nFE^\circ_{\text{cell}}$; a positive $E^\circ_{\text{cell}}$ therefore signals a spontaneous reaction that can be harnessed."},
                {"t": "ex", "title": "Writing the cell reaction and finding E°cell", "q": r"A cell is represented as $\ce{Mg(s) | Mg^2+(aq) || Cu^2+(aq) | Cu(s)}$. Write the anode and cathode half-reactions, the overall cell reaction and calculate $E^\circ_{\text{cell}}$. ($E^\circ_{\ce{Mg^2+/Mg}} = -2.36\ \text{V}$, $E^\circ_{\ce{Cu^2+/Cu}} = +0.34\ \text{V}$)", "steps": [
                    {"h": r"<b>Identify the electrodes:</b> Mg has the more negative reduction potential, so it is oxidised at the anode; $\ce{Cu^2+}$ is reduced at the cathode."},
                    {"h": r"<b>Half-reactions:</b> anode $\ce{Mg(s) -> Mg^2+(aq) + 2e-}$; cathode $\ce{Cu^2+(aq) + 2e- -> Cu(s)}$."},
                    {"h": r"<b>Overall reaction</b> (electrons already balance, $n = 2$): $\ce{Mg(s) + Cu^2+(aq) -> Mg^2+(aq) + Cu(s)}$."},
                    {"h": r"<b>Cell potential:</b> $E^\circ_{\text{cell}} = E^\circ_{\text{cathode}} - E^\circ_{\text{anode}} = 0.34 - (-2.36) = +2.70\ \text{V}$."},
                    {"h": r"The positive value confirms that the reaction as written is spontaneous."},
                ], "ans": r"$\ce{Mg(s) + Cu^2+(aq) -> Mg^2+(aq) + Cu(s)}$, $E^\circ_{\text{cell}} = +2.70\ \text{V}$."},
            ],
        },
        {
            "id": "nernst-equation",
            "kicker": "2.2",
            "title": "The Nernst equation: when concentrations are not 1 M",
            "blocks": [
                {"t": "p", "h": r"Standard potentials assume every ion is at 1 M. Real cells rarely are. Dilute the $\ce{Cu^2+}$ solution in a Daniell cell and there are fewer copper ions to capture electrons, so the cathode pulls less strongly and the cell potential falls. Dilute the $\ce{Zn^2+}$ solution instead and zinc becomes more willing to oxidise, so the potential rises. The <b>Nernst equation</b> turns this qualitative idea into a formula."},
                {"t": "formula", "tex": r"E_{\text{cell}} = E^{\circ}_{\text{cell}} - \frac{RT}{nF}\ln Q = E^{\circ}_{\text{cell}} - \frac{2.303RT}{nF}\log Q", "note": r"$Q$ is the reaction quotient: products divided by reactants, with each concentration raised to the power of its coefficient in the balanced equation. At $298\ \text{K}$, $2.303RT/F = 0.0591\ \text{V}$, so $E_{\text{cell}} = E^\circ_{\text{cell}} - \dfrac{0.0591}{n}\log Q$. For a single electrode, $E = E^\circ + \dfrac{0.0591}{n}\log[\ce{M^{n+}}]$."},
                {"t": "steps", "items": [
                    {"h": r"Start from the free-energy relation at any composition: $\Delta G = \Delta G^\circ + RT\ln Q$."},
                    {"h": r"Put $\Delta G = -nFE_{\text{cell}}$ and $\Delta G^\circ = -nFE^\circ_{\text{cell}}$: $-nFE_{\text{cell}} = -nFE^\circ_{\text{cell}} + RT\ln Q$."},
                    {"h": r"Divide throughout by $-nF$: $E_{\text{cell}} = E^\circ_{\text{cell}} - \dfrac{RT}{nF}\ln Q$."},
                    {"h": r"Convert to base-10 logarithms ($\ln x = 2.303\log x$) and insert $R = 8.314\ \text{J K}^{-1}\text{mol}^{-1}$, $F = 96487\ \text{C mol}^{-1}$, $T = 298\ \text{K}$: the coefficient becomes $0.0591\ \text{V}$."},
                ]},
                {"t": "p", "h": r"Pure solids and liquids — zinc metal, copper metal, water — have unit activity and are left out of $Q$. Gases enter as partial pressures in bar and dissolved ions as molar concentrations. For the Daniell cell, $\ce{Zn(s) + Cu^2+(aq) -> Zn^2+(aq) + Cu(s)}$, we get the tidy expression $Q = [\ce{Zn^2+}]/[\ce{Cu^2+}]$, with $n = 2$."},
                {"t": "formula", "tex": r"E^{\circ}_{\text{cell}} = \frac{RT}{nF}\ln K = \frac{2.303RT}{nF}\log K = \frac{0.0591}{n}\log K \quad (298\ \text{K})", "note": r"At equilibrium the cell is dead: $E_{\text{cell}} = 0$ and $Q = K$. Substituting into the Nernst equation gives the link between the standard potential and the equilibrium constant. A concentration cell, with the same electrode in two different concentrations $c_1 < c_2$, has $E_{\text{cell}} = \dfrac{0.0591}{n}\log\dfrac{c_2}{c_1}$."},
                {"t": "fig", "cap": r"Cell potential against $\log Q$ for the Daniell cell ($n = 2$, 298 K). The graph is a straight line of slope $-0.0591/n = -0.0296\ \text{V}$ per ten-fold change in $Q$; its intercept at $\log Q = 0$ is $E^\circ_{\text{cell}} = 1.10\ \text{V}$.", "svg": r'''<svg class="fg" viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Graph of cell potential against log Q for the Daniell cell">
  <g class="g-grid">
    <line x1="120" y1="235" x2="580" y2="235"/><line x1="120" y1="165" x2="580" y2="165"/><line x1="120" y1="95" x2="580" y2="95"/>
    <line x1="175" y1="60" x2="175" y2="270"/><line x1="230" y1="60" x2="230" y2="270"/><line x1="285" y1="60" x2="285" y2="270"/><line x1="340" y1="60" x2="340" y2="270"/><line x1="395" y1="60" x2="395" y2="270"/><line x1="450" y1="60" x2="450" y2="270"/><line x1="505" y1="60" x2="505" y2="270"/><line x1="560" y1="60" x2="560" y2="270"/>
  </g>
  <path d="M120 60 V270 H580" class="thin"/>
  <line x1="120" y1="82.4" x2="560" y2="247.6" stroke="var(--accent)" stroke-width="3.2" stroke-linecap="round"/>
  <circle cx="340" cy="165" r="6" fill="var(--hi)" stroke="currentColor" stroke-width="1.6"/>
  <line x1="340" y1="165" x2="340" y2="270" class="dash" opacity="0.55"/>
  <text x="352" y="156" class="lbl">log Q = 0, E = E° = 1.10 V</text>
  <circle cx="395" cy="185.7" r="5" fill="currentColor"/>
  <text x="405" y="180" class="lbl-s">log Q = 1, E = 1.07 V</text>
  <text x="398" y="118" class="note">slope = −0.0296 V per decade (n = 2)</text>
  <text x="110" y="100" text-anchor="end" class="lbl-s">1.20</text>
  <text x="110" y="170" text-anchor="end" class="lbl-s">1.10</text>
  <text x="110" y="240" text-anchor="end" class="lbl-s">1.00</text>
  <text x="120" y="292" text-anchor="middle" class="lbl-s">−4</text>
  <text x="230" y="292" text-anchor="middle" class="lbl-s">−2</text>
  <text x="340" y="292" text-anchor="middle" class="lbl-s">0</text>
  <text x="450" y="292" text-anchor="middle" class="lbl-s">+2</text>
  <text x="560" y="292" text-anchor="middle" class="lbl-s">+4</text>
  <text x="574" y="318" text-anchor="end" class="lbl">log Q</text>
  <text x="58" y="168" text-anchor="middle" class="lbl" transform="rotate(-90 58 168)">cell potential, E / V</text>
</svg>'''},
                {"t": "ex", "title": "Applying the Nernst equation to the Daniell cell", "q": r"For $\ce{Zn(s) | Zn^2+(0.10 M) || Cu^2+(0.010 M) | Cu(s)}$ at 298 K, calculate $E_{\text{cell}}$. ($E^\circ_{\text{cell}} = 1.10\ \text{V}$)", "steps": [
                    {"h": r"<b>Cell reaction:</b> $\ce{Zn(s) + Cu^2+(aq) -> Zn^2+(aq) + Cu(s)}$, so $n = 2$."},
                    {"h": r"<b>Reaction quotient:</b> solids are omitted, so $Q = \dfrac{[\ce{Zn^2+}]}{[\ce{Cu^2+}]} = \dfrac{0.10}{0.010} = 10$."},
                    {"h": r"<b>Nernst equation:</b> $E_{\text{cell}} = 1.10 - \dfrac{0.0591}{2}\log 10 = 1.10 - 0.0296 = 1.070\ \text{V}$."},
                    {"h": r"The potential is slightly below the standard value because the anode ion is relatively concentrated and the cathode ion is dilute."},
                ], "ans": r"$E_{\text{cell}} = 1.070\ \text{V}$ (about $1.07\ \text{V}$)."},
                {"t": "ex", "title": "Equilibrium constant from the standard cell potential", "q": r"Calculate the equilibrium constant at 298 K for $\ce{Zn(s) + Cu^2+(aq) -> Zn^2+(aq) + Cu(s)}$. ($E^\circ_{\text{cell}} = 1.10\ \text{V}$)", "steps": [
                    {"h": r"Two electrons are transferred, so $n = 2$."},
                    {"h": r"$\log K = \dfrac{nE^\circ_{\text{cell}}}{0.0591} = \dfrac{2 \times 1.10}{0.0591} = 37.2$."},
                    {"h": r"$K = 10^{37.2} = 1.6 \times 10^{37}$ (using $10^{0.22} \approx 1.66$)."},
                    {"h": r"Such an enormous value means the reaction goes essentially to completion: at equilibrium almost no $\ce{Cu^2+}$ is left."},
                ], "ans": r"$K \approx 1.6 \times 10^{37}$. A positive $E^\circ_{\text{cell}}$ always gives $K > 1$."},
                {"t": "check", "q": r"For the Daniell cell at 298 K, $E_{\text{cell}} = 1.10 - \dfrac{0.0591}{2}\log\dfrac{[\ce{Zn^2+}]}{[\ce{Cu^2+}]}$. What happens to $E_{\text{cell}}$ if the $\ce{ZnSO4}$ solution is diluted ten-fold while the $\ce{CuSO4}$ solution is left unchanged?", "opts": ["It falls by about 0.030 V", "It rises by about 0.030 V", "It rises by about 0.059 V", r"It does not change, because $E^\circ_{\text{cell}}$ is constant"], "ans": 1, "why": r"$Q = [\ce{Zn^2+}]/[\ce{Cu^2+}]$ becomes ten times smaller, so $\log Q$ decreases by 1. Then $E_{\text{cell}} = E^\circ - (0.0591/2)\log Q$ increases by $0.0591/2 \approx 0.030\ \text{V}$. A lower anode-ion concentration makes oxidation of zinc more favourable."},
                {"t": "recall", "q": "What is a concentration cell? Write the expression for its EMF.", "a": r"A concentration cell has the same electrode and the same electrolyte on both sides, but at different concentrations. The cell drives the ion from the more concentrated solution to the more dilute one until the two concentrations become equal. At 298 K, $E_{\text{cell}} = \dfrac{0.0591}{n}\log\dfrac{c_2}{c_1}$, where $c_2 > c_1$."},
            ],
        },
        {
            "id": "gibbs-and-potential",
            "kicker": "2.3",
            "title": "Cell potential, Gibbs energy and spontaneity",
            "blocks": [
                {"t": "p", "h": r"A galvanic cell is an engine that turns the fall in Gibbs energy of a redox reaction into electrical work. If $n$ moles of electrons pass through the circuit and the cell delivers a potential $E_{\text{cell}}$, the electrical work done is $nFE_{\text{cell}}$ coulomb-volts, that is, $nFE_{\text{cell}}$ joules. At constant temperature and pressure this is the maximum useful work the reaction can provide, so it equals the decrease in Gibbs energy: $\Delta G = -nFE_{\text{cell}}$."},
                {"t": "formula", "tex": r"\Delta G = -nFE_{\text{cell}} \qquad \Delta G^{\circ} = -nFE^{\circ}_{\text{cell}} \qquad \Delta G^{\circ} = -RT\ln K", "note": r"$n$ is the number of moles of electrons transferred in the <em>balanced</em> overall equation, $F = 96487\ \text{C mol}^{-1}$, and $\Delta G$ comes out in joules per mole of reaction. Dividing by 1000 gives $\text{kJ mol}^{-1}$. Combining the three equations gives $E^\circ_{\text{cell}} = (RT/nF)\ln K = (0.0591/n)\log K$ at 298 K."},
                {"t": "ex", "title": "Gibbs energy change of the Daniell cell", "q": r"For the Daniell cell, $\ce{Zn(s) + Cu^2+(aq) -> Zn^2+(aq) + Cu(s)}$, $E^\circ_{\text{cell}} = 1.10\ \text{V}$. Calculate $\Delta G^\circ$ for the reaction at 298 K.", "steps": [
                    {"h": r"<b>Electrons transferred:</b> $n = 2$ (one zinc atom gives two electrons, one $\ce{Cu^2+}$ ion accepts two)."},
                    {"h": r"<b>Apply $\Delta G^\circ = -nFE^\circ_{\text{cell}}$:</b> $\Delta G^\circ = -2 \times 96487\ \text{C mol}^{-1} \times 1.10\ \text{V}$."},
                    {"h": r"$\Delta G^\circ = -212271\ \text{J mol}^{-1} \approx -212.3\ \text{kJ mol}^{-1}$."},
                    {"h": r"The negative sign shows that the reaction is spontaneous under standard conditions and can drive the cell."},
                ], "ans": r"$\Delta G^\circ = -212.3\ \text{kJ mol}^{-1}$. Note that $1\ \text{C} \times 1\ \text{V} = 1\ \text{J}$."},
                {"t": "table", "head": [r"$\Delta G$", r"$E_{\text{cell}}$", "$K$", "Behaviour of the reaction as written"], "rows": [
                    ["Negative", "Positive", "$K > 1$", "Spontaneous in the forward direction"],
                    ["Zero", "Zero", "$K = 1$", "At equilibrium; the cell is dead"],
                    ["Positive", "Negative", "$K < 1$", "Non-spontaneous; the reverse reaction is spontaneous"],
                ], "cap": r"One sign tells the whole story. For a spontaneous cell reaction, $\Delta G$ is negative, $E_{\text{cell}}$ is positive and the equilibrium constant exceeds 1."},
                {"t": "p", "h": r"The relation $\Delta G = -nFE_{\text{cell}}$ holds at <em>any</em> composition, not only standard conditions. Since $\Delta G = 0$ at equilibrium, it follows that $E_{\text{cell}}$ must fall to zero when the cell is exhausted; the reaction quotient has then reached $K$. A cell with a large positive $E^\circ$ has a huge $K$ and a strongly negative $\Delta G^\circ$, so its reaction runs almost completely."},
                {"t": "key", "title": "Doubling the equation changes n and ΔG°, not E°", "h": r"$E^\circ_{\text{cell}}$ is an <b>intensive</b> property: it does not depend on how many times the equation is written. Write the Daniell reaction as $\ce{2Zn + 2Cu^2+ -> 2Zn^2+ + 2Cu}$ and $n$ doubles to 4, so $\Delta G^\circ$ doubles to $-424.6\ \text{kJ mol}^{-1}$, but $E^\circ_{\text{cell}}$ stays $1.10\ \text{V}$. The equilibrium constant, however, is squared: $K$ is raised to the same power as the coefficients."},
                {"t": "warn", "title": "Common slip", "h": r"Choose $n$ from the balanced <b>overall</b> equation after the electrons have cancelled — never from one half-reaction alone. In $\ce{Fe(s) + 2Fe^3+(aq) -> 3Fe^2+(aq)}$ the cathode half-reaction is $\ce{Fe^3+ + e- -> Fe^2+}$, yet $n = 2$, because the iron atom supplies two electrons. Also keep $\Delta G$ in joules before converting to $\text{kJ mol}^{-1}$."},
                {"t": "check", "q": r"For the reaction $\ce{2Ag+(aq) + Cu(s) -> 2Ag(s) + Cu^2+(aq)}$, $E^\circ_{\text{cell}} = 0.46\ \text{V}$ at 298 K. Which of the following is correct? ($F = 96487\ \text{C mol}^{-1}$)", "opts": [r"$\Delta G^\circ = +88.8\ \text{kJ mol}^{-1}$ and the reaction is spontaneous", r"$\Delta G^\circ = -88.8\ \text{kJ mol}^{-1}$ and $K > 1$", r"$\Delta G^\circ = -44.4\ \text{kJ mol}^{-1}$ and $K < 1$", r"$\Delta G^\circ = 0$ because the cell is at equilibrium"], "ans": 1, "why": r"Two electrons are transferred ($n = 2$), so $\Delta G^\circ = -nFE^\circ_{\text{cell}} = -2 \times 96487 \times 0.46 = -8.88 \times 10^4\ \text{J mol}^{-1} \approx -88.8\ \text{kJ mol}^{-1}$. A negative $\Delta G^\circ$ means a positive $E^\circ_{\text{cell}}$, so $K > 1$."},
                {"t": "recall", "q": "Why does the potential of a galvanic cell become zero when the cell is completely discharged?", "a": r"When the cell is discharged the reaction has reached equilibrium, so $\Delta G = 0$. Since $\Delta G = -nFE_{\text{cell}}$, $E_{\text{cell}}$ must also be zero: the reaction quotient has become equal to the equilibrium constant."},
            ],
        },
        {
            "id": "conductance",
            "kicker": "2.4",
            "title": "Conductance of electrolytic solutions",
            "blocks": [
                {"t": "table", "head": ["Property", "Metallic (electronic) conduction", "Electrolytic conduction"], "rows": [
                    ["Charge carriers", "Free electrons", "Cations and anions"],
                    ["Movement", "Electrons drift towards the positive terminal", "Ions move towards the oppositely charged electrodes"],
                    ["Chemical change", "None", "Decomposition or deposition occurs at the electrodes"],
                    ["Effect of rising temperature", "Conductivity decreases (ions vibrate more, electrons scatter)", "Conductivity increases (ions move faster, viscosity falls)"],
                    ["Example", "Copper wire", "Salt solution, molten NaCl"],
                ], "cap": "Two very different ways of carrying current. In a metal the current does not alter the substance; in an electrolyte the current is carried by ions that are discharged at the electrodes."},
                {"t": "p", "h": r"Just as a metal wire resists the flow of electrons, a column of solution resists the flow of ions. For a cell of solution of length $l$ and cross-sectional area $A$, the resistance is $R = \rho l/A$, so the <b>conductance</b> $G = 1/R$ is $G = \kappa A/l$, where $\kappa$ (kappa), the <b>conductivity</b>, is the reciprocal of resistivity. Its SI unit is $\text{S m}^{-1}$; chemists often use $\text{S cm}^{-1}$, with $1\ \text{S cm}^{-1} = 100\ \text{S m}^{-1}$. The quantity $l/A$ is the <b>cell constant</b>, fixed by the geometry of the cell."},
                {"t": "formula", "tex": r"G = \frac{1}{R} \qquad \kappa = G \cdot \frac{l}{A} \qquad \Lambda_m = \frac{\kappa}{c}", "note": r"<b>Molar conductivity</b> $\Lambda_m$ is the conductivity divided by the amount concentration of the electrolyte. With $\kappa$ in $\text{S cm}^{-1}$ and $c$ in $\text{mol L}^{-1}$, the working form is $\Lambda_m = \dfrac{1000\,\kappa}{c}\ \text{S cm}^2\text{mol}^{-1}$; the factor 1000 converts litres to $\text{cm}^3$."},
                {"t": "p", "h": r"Conductivity $\kappa$ measures how much current one square centimetre of solution carries, so it depends on <em>how many ions</em> are packed into unit volume. Molar conductivity $\Lambda_m$ asks a fairer question: how much current would one mole of dissolved electrolyte carry if it filled that volume? On dilution, $\kappa$ always falls because there are fewer ions per unit volume, but $\Lambda_m$ rises because each mole of electrolyte now has more room — and, for a weak electrolyte, because it dissociates more."},
                {"t": "fig", "cap": r"Molar conductivity against $\sqrt{c}$. For the strong electrolyte KCl the plot is almost linear, and extrapolating it to $\sqrt{c} = 0$ gives $\Lambda^\circ_m = 150\ \text{S cm}^2\text{mol}^{-1}$. For the weak electrolyte $\ce{CH3COOH}$ the curve drops steeply as concentration grows because the degree of dissociation falls; it cannot be extrapolated reliably, so $\Lambda^\circ_m$ is found by Kohlrausch’s law.", "svg": r'''<svg class="fg" viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Two-panel graph of molar conductivity against square root of concentration for potassium chloride and acetic acid">
  <!-- left panel: KCl -->
  <g class="g-grid">
    <line x1="60" y1="218" x2="300" y2="218"/><line x1="60" y1="146" x2="300" y2="146"/><line x1="60" y1="74" x2="300" y2="74"/>
    <line x1="120" y1="60" x2="120" y2="290"/><line x1="180" y1="60" x2="180" y2="290"/><line x1="240" y1="60" x2="240" y2="290"/>
  </g>
  <path d="M60 60 V290 H300" class="thin"/>
  <line x1="60" y1="74.4" x2="300" y2="88.8" stroke="var(--accent)" stroke-width="3.2" stroke-linecap="round"/>
  <circle cx="60" cy="74.4" r="5.5" fill="var(--hi)" stroke="currentColor" stroke-width="1.6"/>
  <text x="72" y="66" class="lbl-s">Λ°m = 150</text>
  <text x="180" y="36" text-anchor="middle" class="lbl">strong electrolyte: KCl</text>
  <text x="52" y="294" text-anchor="end" class="lbl-s">0</text>
  <text x="52" y="222" text-anchor="end" class="lbl-s">50</text>
  <text x="52" y="150" text-anchor="end" class="lbl-s">100</text>
  <text x="52" y="78" text-anchor="end" class="lbl-s">150</text>
  <text x="60" y="308" text-anchor="middle" class="lbl-s">0</text>
  <text x="180" y="308" text-anchor="middle" class="lbl-s">0.2</text>
  <text x="296" y="308" text-anchor="middle" class="lbl-s">0.4</text>
  <text x="180" y="328" text-anchor="middle" class="lbl-s">√c →</text>
  <!-- right panel: CH3COOH -->
  <g class="g-grid">
    <line x1="400" y1="175" x2="605" y2="175"/><line x1="400" y1="60" x2="605" y2="60"/>
    <line x1="451" y1="60" x2="451" y2="290"/><line x1="502" y1="60" x2="502" y2="290"/><line x1="554" y1="60" x2="554" y2="290"/>
  </g>
  <path d="M400 60 V290 H605" class="thin"/>
  <path d="M400 65.2 C403 150 406 220 416 262 S440 279 451 281 S530 287 603 288" fill="none" stroke="var(--accent)" stroke-width="3.2" stroke-linecap="round"/>
  <circle cx="400" cy="65.2" r="5.5" fill="var(--hi)" stroke="currentColor" stroke-width="1.6"/>
  <text x="424" y="94" class="lbl">Λ°m ≈ 391</text>
  <text x="424" y="114" class="note">reached only at infinite dilution</text>
  <text x="504" y="36" text-anchor="middle" class="lbl">weak electrolyte: CH₃COOH</text>
  <text x="392" y="294" text-anchor="end" class="lbl-s">0</text>
  <text x="392" y="179" text-anchor="end" class="lbl-s">200</text>
  <text x="392" y="64" text-anchor="end" class="lbl-s">400</text>
  <text x="400" y="308" text-anchor="middle" class="lbl-s">0</text>
  <text x="502" y="308" text-anchor="middle" class="lbl-s">0.2</text>
  <text x="603" y="308" text-anchor="middle" class="lbl-s">0.4</text>
  <text x="504" y="328" text-anchor="middle" class="lbl-s">√c →</text>
  <text x="22" y="172" text-anchor="middle" class="lbl-s" transform="rotate(-90 22 172)">molar conductivity, Λm (S cm² mol⁻¹)</text>
</svg>'''},
                {"t": "formula", "tex": r"\Lambda^{\circ}_{m} = \nu_{+}\lambda^{\circ}_{+} + \nu_{-}\lambda^{\circ}_{-} \qquad \alpha = \frac{\Lambda_m}{\Lambda^{\circ}_m} \qquad K_a = \frac{c\,\alpha^2}{1-\alpha}", "note": r"<b>Kohlrausch’s law:</b> at infinite dilution each ion contributes independently, $\lambda^\circ_+$ and $\lambda^\circ_-$ being the limiting ionic molar conductivities. For $\ce{Al2(SO4)3}$, $\Lambda^\circ_m = 2\lambda^\circ(\ce{Al^3+}) + 3\lambda^\circ(\ce{SO4^2-})$. The degree of dissociation $\alpha$ of a weak electrolyte follows from its measured $\Lambda_m$."},
                {"t": "ex", "title": "Limiting molar conductivity by Kohlrausch’s law", "q": r"Given $\Lambda^\circ_m(\ce{HCl}) = 426.2$, $\Lambda^\circ_m(\ce{NaCl}) = 126.4$ and $\Lambda^\circ_m(\ce{CH3COONa}) = 91.0\ \text{S cm}^2\text{mol}^{-1}$ at 298 K, calculate $\Lambda^\circ_m$ of acetic acid, $\ce{CH3COOH}$.", "steps": [
                    {"h": r"<b>Plan:</b> write $\Lambda^\circ_m(\ce{CH3COOH})$ as the sum of the limiting ionic conductivities of $\ce{H+}$ and $\ce{CH3COO-}$."},
                    {"h": r"<b>Build the ions from known salts:</b> $\Lambda^\circ_m(\ce{HCl}) + \Lambda^\circ_m(\ce{CH3COONa}) - \Lambda^\circ_m(\ce{NaCl})$ gives $(\lambda^\circ_{\ce{H+}} + \lambda^\circ_{\ce{Cl-}}) + (\lambda^\circ_{\ce{CH3COO-}} + \lambda^\circ_{\ce{Na+}}) - (\lambda^\circ_{\ce{Na+}} + \lambda^\circ_{\ce{Cl-}})$."},
                    {"h": r"The $\ce{Na+}$ and $\ce{Cl-}$ terms cancel, leaving $\lambda^\circ_{\ce{H+}} + \lambda^\circ_{\ce{CH3COO-}} = \Lambda^\circ_m(\ce{CH3COOH})$."},
                    {"h": r"<b>Substitute:</b> $\Lambda^\circ_m(\ce{CH3COOH}) = 426.2 + 91.0 - 126.4 = 390.8\ \text{S cm}^2\text{mol}^{-1}$."},
                ], "ans": r"$\Lambda^\circ_m(\ce{CH3COOH}) = 390.8\ \text{S cm}^2\text{mol}^{-1}$."},
                {"t": "ex", "title": "Degree of dissociation and dissociation constant from Λm", "q": r"The molar conductivity of a $0.025\ \text{M}$ aqueous solution of acetic acid at 298 K is $39.08\ \text{S cm}^2\text{mol}^{-1}$. Taking $\Lambda^\circ_m(\ce{CH3COOH}) = 390.8\ \text{S cm}^2\text{mol}^{-1}$, calculate the degree of dissociation and the acid dissociation constant $K_a$.", "steps": [
                    {"h": r"<b>Degree of dissociation:</b> $\alpha = \dfrac{\Lambda_m}{\Lambda^\circ_m} = \dfrac{39.08}{390.8} = 0.100$."},
                    {"h": r"<b>Concentration of ions:</b> $[\ce{H+}] = [\ce{CH3COO-}] = c\alpha = 0.025 \times 0.100 = 2.5 \times 10^{-3}\ \text{mol L}^{-1}$; the undissociated acid is $c(1 - \alpha) = 0.0225\ \text{mol L}^{-1}$."},
                    {"h": r"<b>Dissociation constant:</b> $K_a = \dfrac{c\alpha^2}{1 - \alpha} = \dfrac{0.025 \times (0.100)^2}{1 - 0.100} = \dfrac{2.5 \times 10^{-4}}{0.90} = 2.78 \times 10^{-4}$."},
                    {"h": r"Only one molecule in ten has split into ions, which is why acetic acid is a weak electrolyte."},
                ], "ans": r"$\alpha = 0.100$ (10% dissociated) and $K_a = 2.78 \times 10^{-4}\ \text{mol L}^{-1}$."},
                {"t": "p", "h": r"Kohlrausch’s law is more than a shortcut for weak electrolytes. It also gives the solubility of a sparingly soluble salt such as AgCl: its saturated solution is far too dilute for its molar conductivity to be measured by extrapolation, but $\Lambda^\circ_m(\ce{AgCl}) = \lambda^\circ(\ce{Ag+}) + \lambda^\circ(\ce{Cl-})$ is known from other salts, and solubility $= 1000\,\kappa/\Lambda^\circ_m$."},
                {"t": "check", "q": "As acetic acid is diluted with water, its molar conductivity rises sharply. What is the reason?", "opts": ["The number of ions per unit volume increases", "The degree of dissociation increases, so each mole of acid produces more ions", "Each ion moves more slowly in a dilute solution", "The conductivity κ of the solution increases on dilution"], "ans": 1, "why": r"For a weak electrolyte most of the acid is undissociated. On dilution the equilibrium $\ce{CH3COOH <=> H+ + CH3COO-}$ shifts to the right, so $\alpha$ rises and $\Lambda_m = \Lambda^\circ_m\alpha$ increases. The conductivity $\kappa$, which counts ions per unit <em>volume</em>, actually falls on dilution."},
            ],
        },
        {
            "id": "batteries-and-corrosion",
            "kicker": "2.5",
            "title": "Batteries, fuel cells and corrosion",
            "blocks": [
                {"t": "p", "h": r"A <b>battery</b> is one or more galvanic cells joined in series so that their voltages add. A <b>primary battery</b> is used once and thrown away because its reactions cannot be reversed by passing current; a <b>secondary battery</b> (storage cell) is rechargeable because its electrode reactions are reversible. The rules of section 2.1 are all you need to follow either kind."},
                {"t": "p", "h": r"The familiar <b>dry cell</b> has a zinc container as anode, a graphite rod as cathode, and a moist paste of $\ce{MnO2}$, $\ce{NH4Cl}$ and $\ce{ZnCl2}$ as electrolyte. At the anode $\ce{Zn(s) -> Zn^2+(aq) + 2e-}$; at the cathode $\ce{MnO2}$ is reduced, roughly $\ce{2MnO2(s) + 2NH4+(aq) + 2e- -> Mn2O3(s) + 2NH3(g) + H2O(l)}$, giving about 1.5 V. In the <b>mercury cell</b> the anode is zinc, the cathode is $\ce{HgO}$ and the electrolyte is moist $\ce{KOH}$ with $\ce{ZnO}$: $\ce{Zn(s) + HgO(s) -> ZnO(s) + Hg(l)}$, a steady 1.35 V that barely changes as the cell is used, which suits hearing aids and watches."},
                {"t": "formula", "tex": r"\ce{Pb(s) + PbO2(s) + 2H2SO4(aq) -> 2PbSO4(s) + 2H2O(l)}", "note": r"<b>Lead–acid battery (discharge).</b> Anode: $\ce{Pb(s) + SO4^2-(aq) -> PbSO4(s) + 2e-}$. Cathode: $\ce{PbO2(s) + 4H+(aq) + SO4^2-(aq) + 2e- -> PbSO4(s) + 2H2O(l)}$. Six cells in series give about 12 V. Charging reverses both reactions."},
                {"t": "fig", "cap": r"A lead–acid storage battery. Each cell pairs spongy lead with lead dioxide in dilute sulphuric acid; six cells in series give about 12 V. During discharge both electrodes become coated with $\ce{PbSO4}$ and the acid is consumed, so the density of the electrolyte falls — which is how a hydrometer checks whether a battery is charged.", "svg": r'''<svg class="fg" viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Cutaway diagram of a lead-acid battery showing six cells with lead and lead dioxide plates in sulphuric acid">
  <text x="320" y="56" text-anchor="middle" class="lbl">lead–acid battery: six cells in series</text>
  <!-- terminals -->
  <rect x="112" y="80" width="24" height="34" rx="4" class="hi"/>
  <rect x="504" y="80" width="24" height="34" rx="4" class="accfill"/>
  <text x="124" y="72" text-anchor="middle" class="big">−</text>
  <text x="516" y="72" text-anchor="middle" class="big">+</text>
  <text x="320" y="98" text-anchor="middle" class="lbl-s">12 V</text>
  <!-- case -->
  <rect x="70" y="112" width="500" height="176" rx="14" class="paper"/>
  <!-- electrolyte -->
  <rect x="78" y="150" width="484" height="130" rx="8" fill="var(--accent)" opacity="0.16"/>
  <line x1="78" y1="150" x2="562" y2="150" class="dash" opacity="0.55"/>
  <!-- cell dividers -->
  <g class="thin" stroke-dasharray="4 5" opacity="0.7">
    <line x1="153" y1="124" x2="153" y2="278"/><line x1="237" y1="124" x2="237" y2="278"/><line x1="320" y1="124" x2="320" y2="278"/><line x1="403" y1="124" x2="403" y2="278"/><line x1="487" y1="124" x2="487" y2="278"/>
  </g>
  <!-- plates: Pb (hi) and PbO2 (accfill) in each cell -->
  <g>
    <rect x="96" y="166" width="10" height="96" rx="3" class="hi"/><rect x="118" y="166" width="10" height="96" rx="3" class="accfill"/>
    <rect x="180" y="166" width="10" height="96" rx="3" class="hi"/><rect x="202" y="166" width="10" height="96" rx="3" class="accfill"/>
    <rect x="263" y="166" width="10" height="96" rx="3" class="hi"/><rect x="285" y="166" width="10" height="96" rx="3" class="accfill"/>
    <rect x="347" y="166" width="10" height="96" rx="3" class="hi"/><rect x="369" y="166" width="10" height="96" rx="3" class="accfill"/>
    <rect x="430" y="166" width="10" height="96" rx="3" class="hi"/><rect x="452" y="166" width="10" height="96" rx="3" class="accfill"/>
    <rect x="514" y="166" width="10" height="96" rx="3" class="hi"/><rect x="536" y="166" width="10" height="96" rx="3" class="accfill"/>
  </g>
  <text x="320" y="278" text-anchor="middle" class="note">dilute H₂SO₄ (about 38% by mass)</text>
  <!-- legend -->
  <rect x="132" y="304" width="16" height="16" rx="3" class="hi"/>
  <text x="156" y="318" class="lbl-s">Pb plates (anode, −)</text>
  <rect x="356" y="304" width="16" height="16" rx="3" class="accfill"/>
  <text x="380" y="318" class="lbl-s">PbO₂ plates (cathode, +)</text>
</svg>'''},
                {"t": "key", "title": "The hydrogen–oxygen fuel cell", "h": r"A fuel cell is a galvanic cell that is fed continuously with fuel and oxidant, so it never runs flat while the supply lasts. In the $\ce{H2}$–$\ce{O2}$ fuel cell, hydrogen is oxidised at the anode and oxygen reduced at the cathode in concentrated alkali (NaOH/KOH) solution, with porous nickel or platinum–silver electrodes:<br>Anode: $\ce{2H2(g) + 4OH-(aq) -> 4H2O(l) + 4e-}$<br>Cathode: $\ce{O2(g) + 2H2O(l) + 4e- -> 4OH-(aq)}$<br>Overall: $\ce{2H2(g) + O2(g) -> 2H2O(l)}$, $E_{\text{cell}} \approx 1.23\ \text{V}$.<br>Its efficiency is 70–75%, far above a thermal power station, and the only product is drinking water — which is why fuel cells flew on the Apollo spacecraft. It also powers electric buses and cars with no $\ce{CO2}$, $\ce{SO2}$ or nitrogen oxides leaving the tailpipe."},
                {"t": "p", "h": r"<b>Corrosion</b> is the slow eating away of a metal by its surroundings, and rusting of iron is an electrochemical cell in miniature. On the surface of an iron object a thin film of moisture, containing dissolved oxygen and carbon dioxide, acts as the electrolyte. At one region iron loses electrons: $\ce{Fe(s) -> Fe^2+(aq) + 2e-}$ (anodic site). Nearby, oxygen takes them up: $\ce{O2(g) + 2H2O(l) + 4e- -> 4OH-(aq)}$ (cathodic site). The $\ce{Fe^2+}$ and $\ce{OH-}$ ions meet, $\ce{Fe(OH)2}$ forms, and atmospheric oxygen turns it into hydrated iron(III) oxide, $\ce{Fe2O3.xH2O}$ — rust. Water and oxygen are both necessary; that is why a dry climate or a coat of paint slows rusting so effectively."},
                {"t": "table", "head": ["Cell", "Anode", "Cathode", "Electrolyte", "EMF", "Rechargeable?"], "rows": [
                    ["Dry cell (Leclanché)", "Zn", r"Graphite rod, $\ce{MnO2}$", r"Moist paste of $\ce{NH4Cl}$ and $\ce{ZnCl2}$", "≈ 1.5 V", "No"],
                    ["Mercury cell", "Zn", r"$\ce{HgO}$", r"$\ce{KOH}$ + $\ce{ZnO}$ paste", "1.35 V", "No"],
                    ["Lead–acid battery", "Pb", r"$\ce{PbO2}$", r"Dilute $\ce{H2SO4}$ (~38%)", "2 V per cell (12 V for six)", "Yes"],
                    ["Nickel–cadmium cell", "Cd", r"$\ce{NiO(OH)}$", "KOH (alkaline)", "≈ 1.2 V", "Yes"],
                    [r"$\ce{H2}$–$\ce{O2}$ fuel cell", r"$\ce{H2}$ (with catalyst)", r"$\ce{O2}$ (with catalyst)", "Concentrated KOH/NaOH", "≈ 1.23 V", "Continuous fuel supply"],
                ], "cap": "The five cells worth remembering. Notice how the EMF of a lead–acid cell is quoted per cell, while the 12 V of a car battery comes from six cells in series."},
                {"t": "key", "title": "Why zinc protects iron, but tin does not", "h": r"Coating iron with zinc (<b>galvanisation</b>) or with tin are both protective barriers, but only zinc helps when the coat is scratched. Zinc has a more negative standard potential ($-0.76\ \text{V}$) than iron ($-0.44\ \text{V}$), so zinc is the more ready anode: in the presence of moisture zinc corrodes in preference to iron, and iron becomes the cathode and is protected. This is <b>sacrificial protection</b>. Tin sits above iron in the electrochemical series ($-0.14\ \text{V}$), so once the tin coat is broken, iron becomes the anode and rusts faster than it would alone. The same idea on a larger scale is <b>cathodic protection</b>: burying a block of magnesium or aluminium (or connecting the pipe to a negative voltage) turns the iron structure into a cathode."},
                {"t": "check", "q": "During the <em>charging</em> of a lead–acid storage battery, which half-reaction takes place at the cathode?", "opts": [r"$\ce{Pb(s) + SO4^2-(aq) -> PbSO4(s) + 2e-}$", r"$\ce{PbO2(s) + 4H+(aq) + SO4^2-(aq) + 2e- -> PbSO4(s) + 2H2O(l)}$", r"$\ce{PbSO4(s) + 2e- -> Pb(s) + SO4^2-(aq)}$", r"$\ce{2H2O(l) -> O2(g) + 4H+(aq) + 4e-}$"], "ans": 2, "why": r"Charging is an electrolytic process: an external supply forces the reverse of the discharge reactions. The cathode is the electrode where reduction occurs — the negative plate — and there $\ce{PbSO4}$ gains electrons to give lead: $\ce{PbSO4(s) + 2e- -> Pb(s) + SO4^2-(aq)}$. Options (a) and (b) are the discharge reactions at anode and cathode, and (d) is the oxidation that occurs at the positive plate during charging."},
                {"t": "recall", "q": "Why does a galvanised iron sheet resist rusting even when its zinc coating is scratched, whereas a tin-plated sheet rusts at a scratch?", "a": r"Zinc is more electropositive than iron ($E^\circ_{\ce{Zn^2+/Zn}} = -0.76\ \text{V}$ against $-0.44\ \text{V}$ for iron), so at a scratch zinc acts as the anode and corrodes, while iron becomes the cathode and is protected — sacrificial protection. Tin is less electropositive than iron ($E^\circ_{\ce{Sn^2+/Sn}} = -0.14\ \text{V}$), so at a scratch iron becomes the anode, loses electrons and rusts."},
            ],
        },
    ],
    "recap": [
        {"term": "Galvanic cell", "text": r"Spontaneous redox split into half-reactions: oxidation at the anode (negative), reduction at the cathode (positive). Cell notation: $\ce{Zn | Zn^2+ || Cu^2+ | Cu}$; $E^\circ_{\text{cell}} = E^\circ_{\text{cathode}} - E^\circ_{\text{anode}}$."},
        {"term": "Electrochemical series", "text": "More positive $E^\\circ$ means a stronger oxidising agent; more negative $E^\\circ$ means a stronger reducing agent. A species higher in the series oxidises one lower down."},
        {"term": "Nernst equation", "text": r"$E_{\text{cell}} = E^\circ_{\text{cell}} - \dfrac{0.0591}{n}\log Q$ at 298 K. At equilibrium $E_{\text{cell}} = 0$ and $Q = K$, so $E^\circ_{\text{cell}} = \dfrac{0.0591}{n}\log K$."},
        {"term": "Gibbs energy", "text": r"$\Delta G = -nFE_{\text{cell}}$ and $\Delta G^\circ = -nFE^\circ_{\text{cell}} = -RT\ln K$. Spontaneous when $E_{\text{cell}} > 0$, $\Delta G < 0$, $K > 1$."},
        {"term": "Conductance", "text": r"$\kappa = (1/R)(l/A)$; $\Lambda_m = 1000\kappa/c$. $\Lambda_m$ rises on dilution (sharply for weak electrolytes); $\Lambda^\circ_m = \nu_+\lambda^\circ_+ + \nu_-\lambda^\circ_-$ (Kohlrausch) and $\alpha = \Lambda_m/\Lambda^\circ_m$."},
        {"term": "Cells and corrosion", "text": r"Dry cell: $\ce{Zn}$–$\ce{MnO2}$, 1.5 V; mercury cell: $\ce{Zn}$–$\ce{HgO}$, 1.35 V; lead–acid: $\ce{Pb}$–$\ce{PbO2}$ in $\ce{H2SO4}$, 2 V per cell, rechargeable; $\ce{H2}$–$\ce{O2}$ fuel cell: 1.23 V, product water. Rusting: anodic $\ce{Fe -> Fe^2+ + 2e-}$, cathodic $\ce{O2 + 2H2O + 4e- -> 4OH-}$; prevented by galvanisation and cathodic protection."},
    ],
    "bank": {
        "mcq": [
            {"q": r"The EMF of the cell $\ce{Zn(s) | Zn^2+(0.10 M) || Cu^2+(1.0 M) | Cu(s)}$ at 298 K is ($E^\circ_{\text{cell}} = 1.10\ \text{V}$; $2.303RT/F = 0.059\ \text{V}$):", "opts": ["1.10 V", "1.13 V", "1.07 V", "1.04 V"], "ans": 1, "why": r"$Q = [\ce{Zn^2+}]/[\ce{Cu^2+}] = 0.10/1.0 = 0.10$ and $n = 2$. $E_{\text{cell}} = 1.10 - \dfrac{0.059}{2}\log(0.10) = 1.10 - (-0.0295) = 1.13\ \text{V}$. The cell potential is higher than $E^\circ$ because the anode ion is dilute and the cathode ion concentrated."},
            {"q": r"Given $E^\circ_{\ce{Fe^3+/Fe^2+}} = +0.77\ \text{V}$, $E^\circ_{\ce{Br2/Br-}} = +1.09\ \text{V}$, $E^\circ_{\ce{Ag+/Ag}} = +0.80\ \text{V}$, $E^\circ_{\ce{Cl2/Cl-}} = +1.36\ \text{V}$ and $E^\circ_{\ce{MnO4-/Mn^2+}} = +1.51\ \text{V}$ in acid, which species can oxidise $\ce{Fe^2+}$ to $\ce{Fe^3+}$ but cannot oxidise $\ce{Br-}$ to $\ce{Br2}$?", "opts": [r"$\ce{Zn^2+}$", r"$\ce{Cl2}$", r"$\ce{Ag+}$", r"$\ce{MnO4-}$ in acid"], "ans": 2, "why": r"A species must have a higher reduction potential than the couple it oxidises. $\ce{Ag+}$ ($+0.80\ \text{V}$) lies above $\ce{Fe^3+/Fe^2+}$ ($+0.77\ \text{V}$) but below $\ce{Br2/Br-}$ ($+1.09\ \text{V}$), so it can oxidise $\ce{Fe^2+}$ but not $\ce{Br-}$. $\ce{Cl2}$ and acidic $\ce{MnO4-}$ are strong enough to oxidise bromide as well, while $\ce{Zn^2+}$ cannot oxidise $\ce{Fe^2+}$."},
            {"q": r"The conductivity of a $0.10\ \text{M}$ solution of a weak monobasic acid is $4.0 \times 10^{-4}\ \text{S cm}^{-1}$ and its limiting molar conductivity is $400\ \text{S cm}^2\text{mol}^{-1}$. The degree of dissociation of the acid is:", "opts": ["0.010", "0.10", "0.40", "0.004"], "ans": 0, "why": r"$\Lambda_m = \dfrac{1000\kappa}{c} = \dfrac{1000 \times 4.0 \times 10^{-4}}{0.10} = 4.0\ \text{S cm}^2\text{mol}^{-1}$. Then $\alpha = \Lambda_m/\Lambda^\circ_m = 4.0/400 = 0.010$, so the acid is 1% dissociated."},
            {"q": "Which statement about a lead storage battery is correct?", "opts": ["It uses a moist paste of NH₄Cl and ZnCl₂ as electrolyte", "During discharge the concentration of H₂SO₄ increases", "Lead dioxide is the anode and lead is the cathode", "During discharge PbSO₄ is formed at both electrodes and the concentration of H₂SO₄ falls"], "ans": 3, "why": r"During discharge, $\ce{Pb}$ is oxidised to $\ce{PbSO4}$ at the anode and $\ce{PbO2}$ is reduced to $\ce{PbSO4}$ at the cathode, while $\ce{H2SO4}$ is consumed and water is formed: $\ce{Pb + PbO2 + 2H2SO4 -> 2PbSO4 + 2H2O}$. Hence the acid concentration (and density) falls. The NH₄Cl paste belongs to the dry cell, and lead is the anode, not the cathode."},
            {"q": r"For a cell reaction with $n = 2$ and $E^\circ_{\text{cell}} = +0.30\ \text{V}$ at 298 K, the equilibrium constant is about:", "opts": [r"$1.4 \times 10^{5}$", r"$1.4 \times 10^{10}$", r"$2.8 \times 10^{10}$", r"$1.4 \times 10^{20}$"], "ans": 1, "why": r"$\log K = \dfrac{nE^\circ_{\text{cell}}}{0.0591} = \dfrac{2 \times 0.30}{0.0591} = 10.15$, so $K = 10^{10.15} = 1.4 \times 10^{10}$. Forgetting to multiply by $n$, or dividing instead of multiplying, gives the wrong power of ten."},
        ],
        "ar": [
            {"assertion": "For the cell $\\ce{Zn(s) | Zn^2+(aq) || Cu^2+(aq) | Cu(s)}$, doubling the concentration of $\\ce{Zn^2+}$ halves the cell potential.", "reason": "The cell potential depends on the logarithm of the reaction quotient, so it changes by a small additive amount when a concentration is doubled.", "ans": 3, "why": r"At 298 K, $E_{\text{cell}} = 1.10 - \dfrac{0.0591}{2}\log\dfrac{[\ce{Zn^2+}]}{[\ce{Cu^2+}]}$. Doubling $[\ce{Zn^2+}]$ adds $\log 2 = 0.301$ to $\log Q$ and lowers the potential by only $(0.0591/2)(0.301) \approx 0.009\ \text{V}$, bringing it to about 1.091 V — it does not halve it. The assertion is false, but the reason is true."},
            {"assertion": "A salt bridge is necessary to maintain electrical neutrality in a galvanic cell.", "reason": "The salt bridge allows electrons to pass from the anode compartment to the cathode compartment.", "ans": 2, "why": "The assertion is true: without a salt bridge, positive charge would accumulate in the anode solution and negative charge in the cathode solution, stopping the cell within a fraction of a second. The reason is false: electrons travel only through the external wire; the salt bridge carries ions (anions towards the anode, cations towards the cathode)."},
        ],
        "vsa": [
            {"q": r"Write the cell reaction and calculate $E^\circ_{\text{cell}}$ for $\ce{Fe(s) | Fe^2+(aq) || Ag+(aq) | Ag(s)}$ at 298 K. ($E^\circ_{\ce{Fe^2+/Fe}} = -0.44\ \text{V}$, $E^\circ_{\ce{Ag+/Ag}} = +0.80\ \text{V}$)", "a": r"Anode: $\ce{Fe(s) -> Fe^2+(aq) + 2e-}$. Cathode: $\ce{2Ag+(aq) + 2e- -> 2Ag(s)}$. Overall: $\ce{Fe(s) + 2Ag+(aq) -> Fe^2+(aq) + 2Ag(s)}$ ($n = 2$). $E^\circ_{\text{cell}} = E^\circ_{\text{cathode}} - E^\circ_{\text{anode}} = 0.80 - (-0.44) = 1.24\ \text{V}$. The positive value shows the reaction is spontaneous."},
            {"q": "State the two main functions of a salt bridge in a galvanic cell.", "a": r"(i) It completes the electrical circuit by providing a path for the movement of ions from one solution to the other. (ii) It maintains electrical neutrality in both halves of the cell: anions migrate into the anode compartment (where $\ce{Zn^2+}$ is being produced) and cations into the cathode compartment (where $\ce{Cu^2+}$ is being removed). It also prevents the two electrolyte solutions from mixing directly."},
            {"q": "What is meant by the standard electrode potential of a half-cell? Why can the potential of a single electrode not be measured on its own?", "a": r"The standard electrode potential is the potential developed by a half-cell (written as a reduction) relative to the standard hydrogen electrode when all ions are at 1 M, all gases at 1 bar and the temperature is 298 K. A single electrode cannot be measured alone because oxidation and reduction must occur simultaneously: a potential difference needs two electrodes. Only the difference between two electrode potentials can be measured, which is why the SHE is assigned a potential of exactly zero."},
        ],
        "sa": [
            {"q": r"A copper strip is placed in 0.10 M $\ce{AgNO3}$ solution at 298 K. (a) Write the cell reaction. (b) Calculate $E^\circ_{\text{cell}}$. (c) Explain why the solution turns blue. ($E^\circ_{\ce{Cu^2+/Cu}} = +0.34\ \text{V}$, $E^\circ_{\ce{Ag+/Ag}} = +0.80\ \text{V}$)", "a": r"(a) Copper is oxidised and silver ions are reduced: $\ce{Cu(s) + 2Ag+(aq) -> Cu^2+(aq) + 2Ag(s)}$; $n = 2$. (b) $E^\circ_{\text{cell}} = E^\circ_{\text{cathode}} - E^\circ_{\text{anode}} = 0.80 - 0.34 = 0.46\ \text{V}$, positive, so the reaction is spontaneous. (c) Copper atoms enter the solution as $\ce{Cu^2+}$ ions. Hydrated $\ce{Cu^2+}$ ions absorb red light and transmit blue, so as their concentration increases the solution turns blue; the colourless $\ce{Ag+}$ ions leave the solution and silver deposits on the strip."},
            {"q": "Give reasons for the following: (i) The molar conductivity of acetic acid increases steeply on dilution while that of KCl increases only slightly. (ii) A galvanised iron article does not rust even when its zinc coating is scratched.", "a": r"(i) Acetic acid is a weak electrolyte, largely undissociated in concentrated solution. On dilution its dissociation equilibrium shifts towards ions, so $\alpha$ rises sharply and $\Lambda_m = \Lambda^\circ_m\alpha$ increases steeply. KCl is a strong electrolyte, completely dissociated at all concentrations; dilution only weakens the interionic attractions, so its $\Lambda_m$ increases slightly. (ii) Zinc is more electropositive than iron ($E^\circ_{\ce{Zn^2+/Zn}} = -0.76\ \text{V}$, $E^\circ_{\ce{Fe^2+/Fe}} = -0.44\ \text{V}$). At a scratch zinc acts as the anode and is oxidised preferentially while iron becomes the cathode and is protected — sacrificial protection."},
            {"q": r"The conductivity of a saturated solution of AgCl in water at 298 K is $1.86 \times 10^{-6}\ \text{S cm}^{-1}$. Given $\lambda^\circ(\ce{Ag+}) = 61.9$ and $\lambda^\circ(\ce{Cl-}) = 76.3\ \text{S cm}^2\text{mol}^{-1}$, calculate the solubility of AgCl in mol L⁻¹ and its solubility product.", "a": r"$\Lambda^\circ_m(\ce{AgCl}) = \lambda^\circ(\ce{Ag+}) + \lambda^\circ(\ce{Cl-}) = 61.9 + 76.3 = 138.2\ \text{S cm}^2\text{mol}^{-1}$. Since the solution is extremely dilute, $\Lambda_m \approx \Lambda^\circ_m$. Solubility $s = \dfrac{1000\kappa}{\Lambda^\circ_m} = \dfrac{1000 \times 1.86 \times 10^{-6}}{138.2} = 1.35 \times 10^{-5}\ \text{mol L}^{-1}$. For $\ce{AgCl(s) <=> Ag+(aq) + Cl-(aq)}$, $K_{sp} = s^2 = (1.35 \times 10^{-5})^2 = 1.8 \times 10^{-10}$."},
        ],
        "la": [
            {"q": r"(a) Derive the Nernst equation $E_{\text{cell}} = E^\circ_{\text{cell}} - \dfrac{0.0591}{n}\log Q$ at 298 K from $\Delta G = \Delta G^\circ + RT\ln Q$. (b) For $\ce{Cd(s) | Cd^2+(0.10 M) || Ag+(0.10 M) | Ag(s)}$ at 298 K, write the cell reaction and calculate $E_{\text{cell}}$. ($E^\circ_{\ce{Cd^2+/Cd}} = -0.40\ \text{V}$, $E^\circ_{\ce{Ag+/Ag}} = +0.80\ \text{V}$)", "a": r"(a) For a cell reaction transferring $n$ electrons, $\Delta G = -nFE_{\text{cell}}$ and $\Delta G^\circ = -nFE^\circ_{\text{cell}}$. Substituting in $\Delta G = \Delta G^\circ + RT\ln Q$: $-nFE_{\text{cell}} = -nFE^\circ_{\text{cell}} + RT\ln Q$. Dividing by $-nF$: $E_{\text{cell}} = E^\circ_{\text{cell}} - \dfrac{RT}{nF}\ln Q$. Replacing $\ln Q$ by $2.303\log Q$ and inserting $R = 8.314\ \text{J K}^{-1}\text{mol}^{-1}$, $T = 298\ \text{K}$ and $F = 96487\ \text{C mol}^{-1}$ gives $\dfrac{2.303RT}{F} = 0.0591\ \text{V}$, so $E_{\text{cell}} = E^\circ_{\text{cell}} - \dfrac{0.0591}{n}\log Q$.<br>(b) Anode: $\ce{Cd(s) -> Cd^2+(aq) + 2e-}$; cathode: $\ce{2Ag+(aq) + 2e- -> 2Ag(s)}$. Overall: $\ce{Cd(s) + 2Ag+(aq) -> Cd^2+(aq) + 2Ag(s)}$, $n = 2$. $E^\circ_{\text{cell}} = 0.80 - (-0.40) = 1.20\ \text{V}$. $Q = \dfrac{[\ce{Cd^2+}]}{[\ce{Ag+}]^2} = \dfrac{0.10}{(0.10)^2} = 10$. $E_{\text{cell}} = 1.20 - \dfrac{0.0591}{2}\log 10 = 1.20 - 0.0296 = 1.170\ \text{V}$."},
            {"q": r"(a) Explain the working of a lead storage battery during discharge and charging, writing the electrode reactions. (b) Why does the density of the electrolyte fall during discharge? (c) What is cathodic protection? Give one example.", "a": r"(a) <b>Discharge</b> (galvanic action): anode $\ce{Pb(s) + SO4^2-(aq) -> PbSO4(s) + 2e-}$; cathode $\ce{PbO2(s) + 4H+(aq) + SO4^2-(aq) + 2e- -> PbSO4(s) + 2H2O(l)}$. Overall: $\ce{Pb(s) + PbO2(s) + 2H2SO4(aq) -> 2PbSO4(s) + 2H2O(l)}$. Each cell gives about 2 V; six cells in series give 12 V. <b>Charging</b> (electrolysis): an external source reverses the reactions. At the negative plate (cathode) $\ce{PbSO4(s) + 2e- -> Pb(s) + SO4^2-(aq)}$; at the positive plate (anode) $\ce{PbSO4(s) + 2H2O(l) -> PbO2(s) + 4H+(aq) + SO4^2-(aq) + 2e-}$. Thus Pb, $\ce{PbO2}$ and $\ce{H2SO4}$ are regenerated.<br>(b) Discharge consumes $\ce{H2SO4}$ and produces water, so the concentration (and hence density) of the acid falls; it rises again on charging.<br>(c) Cathodic protection is a technique in which a more reactive metal is connected to or coated on an iron structure so that the iron is forced to act as the cathode. The reactive metal acts as the anode and corrodes instead. Example: connecting blocks of magnesium or zinc to buried iron pipes, or coating iron with zinc (galvanisation)."},
        ],
        "cb": [
            {"title": "A cell under inspection", "intro": r"A student sets up the cell $\ce{Zn(s) | Zn^2+(0.10 M) || Cu^2+(0.050 M) | Cu(s)}$ at 298 K. For this cell $E^\circ_{\text{cell}} = 1.10\ \text{V}$. Use $2.303RT/F = 0.0591\ \text{V}$ and $\log 2 = 0.301$.", "parts": [
                {"q": "Write the half-reaction occurring at the anode and at the cathode.", "a": r"Anode (oxidation): $\ce{Zn(s) -> Zn^2+(aq) + 2e-}$. Cathode (reduction): $\ce{Cu^2+(aq) + 2e- -> Cu(s)}$.", "m": 1},
                {"q": "Write the overall cell reaction and state the number of electrons, $n$, transferred.", "a": r"Adding the half-reactions: $\ce{Zn(s) + Cu^2+(aq) -> Zn^2+(aq) + Cu(s)}$. Two electrons are transferred, so $n = 2$.", "m": 1},
                {"q": "Calculate the cell potential at 298 K.", "a": r"$Q = \dfrac{[\ce{Zn^2+}]}{[\ce{Cu^2+}]} = \dfrac{0.10}{0.050} = 2$ (solids are omitted). $E_{\text{cell}} = E^\circ_{\text{cell}} - \dfrac{0.0591}{n}\log Q = 1.10 - \dfrac{0.0591}{2}\log 2 = 1.10 - 0.02955 \times 0.301 = 1.10 - 0.0089 = 1.091\ \text{V}$.", "m": 2},
                {"q": r"How would the cell potential change if $[\ce{Cu^2+}]$ were raised to $1.0\ \text{M}$ while $[\ce{Zn^2+}]$ stayed at $0.10\ \text{M}$? Give the new value.", "a": r"Now $Q = 0.10/1.0 = 0.10$, so $E_{\text{cell}} = 1.10 - 0.02955\log(0.10) = 1.10 + 0.02955 = 1.130\ \text{V}$. The potential increases, because a higher cathode-ion concentration makes the reduction of $\ce{Cu^2+}$ more favourable (a smaller reaction quotient).", "m": 1},
            ]},
        ],
    },
}


from content.chapters.deep.c02 import EXTRA as _AUTO_EXTRA

CHAPTER["sections"].extend(_AUTO_EXTRA)
