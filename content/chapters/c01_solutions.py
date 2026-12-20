CHAPTER = {
    "slug": "solutions",
    "number": 1,
    "unit_label": "Unit I",
    "title": "Solutions",
    "marks": 7,
    "minutes": 15,
    "accent": "#1f5fd0",
    "tagline": "Why salt vanishes in water, why road salt melts ice, and why a drip in a hospital has to be exactly 0.9% salt.",
    "emblem": r'''
<svg viewBox="0 0 240 240" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="A flask of bright solution with bubbles and ions">
  <circle cx="120" cy="122" r="104" fill="rgba(255,255,255,0.10)" stroke="rgba(255,255,255,0.55)" stroke-width="2" stroke-dasharray="4 8"/>
  <path d="M73 150 H167 L154 182 a14 14 0 0 1 -13 8 H99 a14 14 0 0 1 -13 -8 Z" fill="#e6ff4d"/>
  <path d="M73 150 H167 L154 182 a14 14 0 0 1 -13 8 H99 a14 14 0 0 1 -13 -8 Z" fill="none" stroke="rgba(15,27,45,0.35)" stroke-width="2"/>
  <g fill="#fff" opacity="0.9">
    <circle cx="102" cy="166" r="6"/><circle cx="128" cy="152" r="4"/><circle cx="143" cy="170" r="3"/><circle cx="116" cy="180" r="2.6"/>
  </g>
  <g fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">
    <path d="M108 42 v42 L60 174 a16 16 0 0 0 14 22 h92 a16 16 0 0 0 14 -22 L132 84 V42"/>
    <path d="M97 42 h46"/>
    <path d="M75 150 h90" stroke-dasharray="2 8" stroke-width="3"/>
  </g>
  <g fill="#fff" opacity="0.75">
    <circle cx="118" cy="120" r="5"/><circle cx="140" cy="134" r="3.4"/><circle cx="102" cy="136" r="3.8"/>
  </g>
  <circle cx="54" cy="100" r="14" fill="#fff"/><text x="54" y="105" text-anchor="middle" font-family="Instrument Sans, sans-serif" font-size="15" font-weight="700" fill="#0f1b2d">+</text>
  <circle cx="188" cy="86" r="14" fill="#e6ff4d" stroke="#fff" stroke-width="2.5"/><text x="188" y="91" text-anchor="middle" font-family="Instrument Sans, sans-serif" font-size="17" font-weight="700" fill="#0f1b2d">−</text>
  <path d="M196 34 l4 9 9 4 -9 4 -4 9 -4 -9 -9 -4 9 -4 z" fill="#e6ff4d"/>
  <path d="M38 46 l3 6 6 3 -6 3 -3 6 -3 -6 -6 -3 6 -3 z" fill="rgba(255,255,255,0.8)"/>
</svg>''',
    "hook": [
        "Drop a pinch of salt into water and it disappears. Nothing fizzes, nothing glows — the crystal simply lets go of its ions and they wander off among the water molecules. That quiet vanishing act is the starting point for everything in this chapter: vapour pressure, boiling points, freezing points and the reason a hospital drip is mixed to a very exact strength.",
        "Solutions matter because most of the chemistry you meet — inside a cell, in a beaker, in a battery, in a glacier — happens in solution. Once you can describe a solution by what is dissolved and how much, you can predict how it will behave when you heat it, cool it, or push it up against a membrane.",
    ],
    "objectives": [
        "describe the different types of solutions and express concentration as molality, molarity, mole fraction or mass percent",
        "state Raoult’s law and explain, in particles, why a non-volatile solute lowers vapour pressure",
        "tell ideal and non-ideal solutions apart, and link the direction of deviation to the forces between molecules",
        "calculate boiling-point elevation, freezing-point depression and osmotic pressure — and find molar masses from them",
        "use the van’t Hoff factor to account for solutes that dissociate or associate",
    ],
    "sections": [
        {
            "id": "what-dissolves",
            "kicker": "1.1",
            "title": "What dissolves in what",
            "blocks": [
                {"t": "p", "h": r"A <b>solution</b> is a homogeneous mixture of two or more substances. The substance present in the smaller amount is the <b>solute</b>; the one that does the dissolving is the <b>solvent</b>. The rule of thumb is <b>like dissolves like</b>: polar solutes find friends among polar solvents (salt in water), non-polar solutes among non-polar solvents (iodine in $\ce{CCl4}$), and gas mixes freely with gas."},
                {"t": "table", "head": ["Solute", "Solvent", "State of solution", "Example"], "rows": [
                    ["Gas", "Gas", "Gas", "Oxygen in nitrogen — air"],
                    ["Gas", "Liquid", "Liquid", "Carbon dioxide in water — soda"],
                    ["Gas", "Solid", "Solid", "Hydrogen in palladium"],
                    ["Liquid", "Liquid", "Liquid", "Ethanol in water"],
                    ["Solid", "Liquid", "Liquid", "Salt or sugar in water"],
                    ["Solid", "Solid", "Solid", "Zinc in copper — brass"],
                ], "cap": "Nine combinations are possible; these six are the ones examiners ask for. Read the first two columns, then the state of the mixture."},
                {"t": "p", "h": r"A chemist needs to say <em>how much</em> solute is present, and there is more than one honest way to do it. The four you must know are mass percent, molarity, molality and mole fraction."},
                {"t": "formula", "tex": r"m = \frac{n_{\text{solute}}}{w_{\text{solvent (kg)}}} \qquad x_A = \frac{n_A}{n_A + n_B}", "note": "Molality $m$ uses kilograms of <em>solvent</em>; mole fraction $x_A$ is moles of $A$ divided by total moles. Both are ratios of masses or moles."},
                {"t": "formula", "tex": r"M = \frac{n_{\text{solute}}}{V_{\text{solution (L)}}} \qquad \text{mass \%} = \frac{\text{mass of solute}}{\text{mass of solution}} \times 100", "note": "Molarity uses litres of <em>solution</em>; mass percent compares grams with grams."},
                {"t": "key", "title": "Molarity moves with the weather. Molality does not.", "h": r"Volume expands when a solution warms, so <b>molarity changes with temperature</b>. Molality and mole fraction are built from masses and moles, which do not stretch, so they are the safer units for colligative-property calculations."},
                {"t": "p", "h": r"Gases are fussier. The solubility of a gas in a liquid is governed by <b>Henry’s law</b>: at constant temperature, the partial pressure of the gas above the liquid is proportional to the amount dissolved."},
                {"t": "formula", "tex": r"p = K_H\, x", "note": "Henry’s law: $K_H$ is the Henry’s law constant (depends on the gas, solvent and temperature). Dissolving a gas is exothermic, so <b>solubility falls as temperature rises</b> — which is why warm soda fizzes out."},
                {"t": "ex", "title": "Mole fraction and molality, from grams", "q": r"$18\ \text{g}$ of glucose ($\ce{C6H12O6}$, $M = 180\ \text{g mol}^{-1}$) is dissolved in $500\ \text{g}$ of water. Find the mole fraction of glucose and the molality of the solution.", "steps": [
                    {"h": r"<b>Moles of glucose:</b> $n_{\text{glucose}} = 18 / 180 = 0.10\ \text{mol}$."},
                    {"h": r"<b>Moles of water:</b> $n_{\text{water}} = 500 / 18 = 27.8\ \text{mol}$ (taking $M = 18\ \text{g mol}^{-1}$)."},
                    {"h": r"<b>Mole fraction:</b> $x_{\text{glucose}} = \dfrac{0.10}{0.10 + 27.8} = 3.6 \times 10^{-3}$."},
                    {"h": r"<b>Molality:</b> solvent is $0.500\ \text{kg}$, so $m = \dfrac{0.10}{0.500} = 0.20\ \text{mol kg}^{-1}$."},
                ], "ans": r"$x_{\text{glucose}} = 3.6 \times 10^{-3}$ and $m = 0.20\ \text{mol kg}^{-1}$."},
                {"t": "warn", "title": "Common slip", "h": r"Molality divides by kilograms of <b>solvent</b>, not kilograms of solution. Mole fraction has no units, and its two values always add up to 1."},
                {"t": "check", "q": "Which concentration term changes when a solution is warmed and its volume expands?", "opts": ["Mole fraction", "Molality", "Molarity", "Mass percent"], "ans": 2, "why": r"Molarity is moles of solute per litre of <em>solution</em>. Heating expands the solution, so the denominator grows and molarity falls. The other three depend only on masses or moles."},
            ],
        },
        {
            "id": "vapour-pressure",
            "kicker": "1.2",
            "title": "Why the vapour pressure falls",
            "blocks": [
                {"t": "p", "h": r"Leave a glass of water in a closed room and, at equilibrium, the vapour above it has a steady pressure — the <b>vapour pressure</b> of water at that temperature. Molecules leave the surface and return to it at the same rate. Now dissolve some sugar in the water. Sugar is non-volatile: its molecules stay in the liquid, but they occupy part of the surface and get in the way of escaping water molecules. Fewer water molecules escape, so the vapour pressure is <b>lower</b>."},
                {"t": "p", "h": r"Raoult’s law turns that picture into arithmetic. For a solution of two volatile liquids A and B, the <b>partial vapour pressure of each component is directly proportional to its mole fraction</b> in the solution."},
                {"t": "formula", "tex": r"p_A = p_A^\circ\, x_A \qquad p_B = p_B^\circ\, x_B \qquad p_{\text{total}} = p_A + p_B", "note": "$p_A^\\circ$ and $p_B^\\circ$ are the vapour pressures of the <em>pure</em> liquids at the same temperature."},
                {"t": "fig", "cap": r"Vapour pressure against composition for an ideal solution of two volatile liquids. Each straight line is Raoult’s law for one component; the total pressure lies between the two pure vapour pressures, $p_B^\circ$ and $p_A^\circ$.", "svg": r'''<svg class="fg" viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Graph of vapour pressure against mole fraction for an ideal solution">
  <g class="g-grid">
    <line x1="84" y1="208" x2="584" y2="208"/><line x1="84" y1="144" x2="584" y2="144"/><line x1="84" y1="80" x2="584" y2="80"/>
    <line x1="204" y1="48" x2="204" y2="272"/><line x1="324" y1="48" x2="324" y2="272"/><line x1="444" y1="48" x2="444" y2="272"/><line x1="564" y1="48" x2="564" y2="272"/>
  </g>
  <g class="thin" opacity="0.7">
    <line x1="84" y1="272" x2="584" y2="272"/><line x1="84" y1="48" x2="84" y2="272"/>
  </g>
  <line x1="84" y1="144" x2="584" y2="144" class="dash" opacity="0.45"/>
  <line x1="84" y1="80" x2="584" y2="80" class="dash" opacity="0.45"/>
  <!-- curves -->
  <line x1="84" y1="272" x2="584" y2="80" stroke="var(--accent)" stroke-width="3.2" stroke-linecap="round"/>
  <line x1="84" y1="144" x2="584" y2="272" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-dasharray="9 7"/>
  <line x1="84" y1="144" x2="584" y2="80" stroke="currentColor" stroke-width="3.4" stroke-linecap="round"/>
  <!-- legend -->
  <g transform="translate(104 24)">
    <rect x="0" y="0" width="214" height="88" rx="12" class="paper"/>
    <line x1="14" y1="22" x2="46" y2="22" stroke="currentColor" stroke-width="3.4" stroke-linecap="round"/>
    <text x="56" y="27" class="lbl">total pressure, p</text>
    <line x1="14" y1="48" x2="46" y2="48" stroke="var(--accent)" stroke-width="3.2" stroke-linecap="round"/>
    <text x="56" y="53" class="lbl">p of A (more volatile)</text>
    <line x1="14" y1="74" x2="46" y2="74" stroke="currentColor" stroke-width="3" stroke-dasharray="8 6" stroke-linecap="round"/>
    <text x="56" y="79" class="lbl">p of B</text>
  </g>
  <!-- point markers -->
  <circle cx="324" cy="112" r="5" fill="currentColor"/>
  <text x="336" y="120" class="note">p total = 50</text>
  <circle cx="584" cy="80" r="5.5" fill="var(--accent)" stroke="currentColor" stroke-width="1.5"/>
  <circle cx="84" cy="144" r="5.5" fill="var(--hi)" stroke="currentColor" stroke-width="1.5"/>
  <!-- axis labels -->
  <text x="74" y="150" text-anchor="end" class="lbl">p°B</text>
  <text x="74" y="86" text-anchor="end" class="lbl">p°A</text>
  <text x="84" y="292" text-anchor="middle" class="lbl">0</text>
  <text x="584" y="292" text-anchor="middle" class="lbl">1</text>
  <text x="334" y="308" text-anchor="middle" class="lbl">mole fraction of A, xA</text>
  <text x="30" y="160" text-anchor="middle" class="lbl" transform="rotate(-90 30 160)">vapour pressure →</text>
</svg>'''},
                {"t": "p", "h": r"For a solution containing a <b>non-volatile</b> solute, only the solvent contributes to the vapour pressure, and the lowering follows a beautifully simple result: the <b>relative lowering of vapour pressure equals the mole fraction of the solute</b>."},
                {"t": "formula", "tex": r"\frac{p^\circ - p}{p^\circ} = x_{\text{solute}}", "note": r"$p^\circ$ is the vapour pressure of the pure solvent; $p$ is that of the solution. This is also the first of the four colligative properties."},
                {"t": "ex", "title": "Mole fraction from a pressure measurement", "q": r"At $25^\circ\text{C}$ the vapour pressure of pure water is $23.8\ \text{mm Hg}$. A dilute aqueous solution of a non-volatile solute has a vapour pressure of $23.4\ \text{mm Hg}$. Find the mole fraction of the solute.", "steps": [
                    {"h": r"The lowering is $p^\circ - p = 23.8 - 23.4 = 0.4\ \text{mm Hg}$."},
                    {"h": r"Relative lowering: $\dfrac{p^\circ - p}{p^\circ} = \dfrac{0.4}{23.8} = 0.0168$."},
                    {"h": r"By Raoult’s law this equals the mole fraction of the solute: $x_{\text{solute}} = 0.0168 \approx 1.7 \times 10^{-2}$."},
                ], "ans": r"$x_{\text{solute}} \approx 0.017$ — a very dilute solution, as the small pressure drop suggests."},
                {"t": "recall", "q": "A non-volatile solute is added to a solvent. What happens to the vapour pressure, and why?", "a": r"The vapour pressure <b>falls</b>. Solute particles occupy part of the liquid surface and reduce the number of solvent molecules able to escape into the vapour phase."},
            ],
        },
        {
            "id": "ideal-nonideal",
            "kicker": "1.3",
            "title": "Ideal, non-ideal — and the forces behind them",
            "blocks": [
                {"t": "p", "h": r"A solution that obeys Raoult’s law over the <b>entire</b> range of concentration is called an <b>ideal solution</b>. Two things follow: no heat is absorbed or released on mixing ($\Delta H_{\text{mix}} = 0$), and the volumes simply add up ($\Delta V_{\text{mix}} = 0$). At the particle level, A–A, B–B and A–B attractions must all be about as strong as each other — the molecules hardly notice whose neighbour changed."},
                {"t": "p", "h": r"Most real solutions are a little non-ideal. If A–B attractions are <b>weaker</b> than the original A–A and B–B attractions, molecules slip out of the liquid more easily: vapour pressure is <b>higher</b> than Raoult’s law predicts (positive deviation) and the process is endothermic. If A–B attractions are <b>stronger</b> — often because a new hydrogen bond forms — molecules are held back: vapour pressure is <b>lower</b> than predicted (negative deviation) and mixing releases heat."},
                {"t": "table", "head": ["", "Positive deviation", "Negative deviation"], "rows": [
                    ["A–B forces compared with A–A and B–B", "Weaker", "Stronger"],
                    ["Vapour pressure", "Higher than Raoult’s law predicts", "Lower than Raoult’s law predicts"],
                    ["Heat on mixing", "Absorbed (endothermic)", "Released (exothermic)"],
                    ["Azeotrope formed", "Minimum-boiling", "Maximum-boiling"],
                    ["Example", "Ethanol + acetone (or hexane)", "Chloroform + acetone (hydrogen bonding)"],
                ], "cap": "One table, both deviations. If the new neighbours attract each other <em>less</em> than their old partners, the mixture escapes more easily."},
                {"t": "key", "title": "Why acetone and chloroform feel warm on mixing", "h": r"Chloroform ($\ce{CHCl3}$) has a slightly acidic hydrogen; acetone has a basic oxygen. Together they form an intermolecular hydrogen bond. The new attraction is stronger than either liquid had on its own, so molecules escape less readily, the vapour pressure <b>falls below</b> Raoult’s law, and the flask warms up. That is negative deviation."},
                {"t": "p", "h": r"When a mixture’s vapour pressure is higher than either component’s, it boils at a <em>lower</em> temperature than both — a minimum-boiling azeotrope such as 95.6% ethanol in water. When the vapour pressure is dragged down, the mixture boils <em>higher</em> than either pure liquid — a maximum-boiling azeotrope such as nitric acid–water. Azeotropes are why you cannot get 100% ethanol by ordinary distillation."},
                {"t": "check", "q": "A mixture of acetone and chloroform shows negative deviation from Raoult’s law. Which statement explains why?", "opts": ["Acetone–chloroform attractions are weaker than the pure liquids’ own attractions", "Acetone and chloroform form hydrogen bonds with each other", "Mixing absorbs heat from the surroundings", "Chloroform is non-polar and cannot mix with acetone"], "ans": 1, "why": "Stronger A–B attractions (here, intermolecular hydrogen bonding between the acidic H of chloroform and the carbonyl oxygen of acetone) lower the escaping tendency, so the vapour pressure is lower than Raoult’s law predicts."},
            ],
        },
        {
            "id": "colligative",
            "kicker": "1.4",
            "title": "Colligative properties: what counting particles buys you",
            "blocks": [
                {"t": "p", "h": r"Add sugar or add urea to the same mass of water and the boiling point rises by almost exactly the same amount, mole for mole. The identity of the solute hardly matters; only the <b>number of solute particles</b> does. Properties that behave this way in dilute solutions are called <b>colligative properties</b>. There are four, and all of them grow out of the lowering of vapour pressure you met in section 1.2."},
                {"t": "list", "items": [
                    r"<b>Relative lowering of vapour pressure</b> — $(p^\circ - p)/p^\circ = x_{\text{solute}}$",
                    r"<b>Elevation of boiling point</b> — the solution boils above the pure solvent’s boiling point",
                    r"<b>Depression of freezing point</b> — the solution freezes below the pure solvent’s freezing point",
                    r"<b>Osmotic pressure</b> — the pressure needed to stop solvent flowing through a membrane into the solution",
                ]},
                {"t": "formula", "tex": r"\Delta T_b = K_b\, m \qquad \Delta T_f = K_f\, m", "note": r"$m$ is molality; $K_b$ is the molal elevation constant (ebullioscopic constant) and $K_f$ the molal depression constant (cryoscopic constant). For water: $K_b = 0.512\ \text{K kg mol}^{-1}$, $K_f = 1.86\ \text{K kg mol}^{-1}$."},
                {"t": "p", "h": r"Why does the boiling point rise? A liquid boils when its vapour pressure equals the outside pressure. Because the solution’s vapour pressure is lowered, it has to be heated to a <b>higher</b> temperature before it catches up with the atmosphere. For the same reason it must be cooled further before its vapour pressure drops enough for crystals to form, so it freezes <b>lower</b>."},
                {"t": "fig", "cap": r"Osmosis. Solvent molecules cross the semipermeable membrane from the pure solvent into the solution, where the solvent’s chemical potential is lower. The pressure that would have to be applied to the solution side to stop that flow is the osmotic pressure, $\pi$.", "svg": r'''<svg class="fg" viewBox="0 0 640 330" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Osmosis across a semipermeable membrane">
  <!-- tank -->
  <rect x="78" y="74" width="484" height="206" rx="16" class="paper"/>
  <!-- liquids -->
  <path d="M80 150 h238 v114 a14 14 0 0 1 -14 14 h-210 a14 14 0 0 1 -14 -14 z" fill="#dbe8fb"/>
  <path d="M322 118 h238 v146 a14 14 0 0 1 -14 14 h-210 a14 14 0 0 1 -14 -14 z" fill="color-mix(in srgb, var(--accent) 24%, var(--fig-paper))"/>
  <line x1="80" y1="150" x2="318" y2="150" stroke="currentColor" stroke-width="2" stroke-dasharray="3 6"/>
  <line x1="322" y1="118" x2="560" y2="118" stroke="currentColor" stroke-width="2" stroke-dasharray="3 6"/>
  <!-- membrane -->
  <line x1="320" y1="74" x2="320" y2="280" stroke="currentColor" stroke-width="7" stroke-dasharray="2 11" stroke-linecap="round"/>
  <!-- solute dots -->
  <g fill="var(--accent)">
    <circle cx="368" cy="142" r="7"/><circle cx="408" cy="176" r="7"/><circle cx="360" cy="212" r="7"/><circle cx="452" cy="150" r="7"/><circle cx="494" cy="196" r="7"/><circle cx="512" cy="146" r="7"/><circle cx="420" cy="234" r="7"/><circle cx="476" cy="248" r="7"/><circle cx="358" cy="260" r="7"/><circle cx="528" cy="252" r="7"/>
  </g>
  <!-- solvent molecules left -->
  <g fill="#7aa7e8">
    <circle cx="128" cy="190" r="6"/><circle cx="176" cy="236" r="6"/><circle cx="118" cy="250" r="6"/><circle cx="214" cy="196" r="6"/><circle cx="262" cy="238" r="6"/><circle cx="226" cy="258" r="6"/><circle cx="166" cy="172" r="6"/><circle cx="272" cy="188" r="6"/>
  </g>
  <!-- flow arrow -->
  <path d="M214 112 H414" fill="none" stroke="var(--accent)" stroke-width="5" stroke-linecap="round"/>
  <path d="M412 98 l22 14 -22 14" fill="none" stroke="var(--accent)" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
  <text x="300" y="60" text-anchor="middle" class="lbl" style="fill:var(--accent)">net flow of solvent →</text>
  <text x="190" y="322" text-anchor="middle" class="lbl">pure solvent</text>
  <text x="440" y="322" text-anchor="middle" class="lbl">solution</text>
  <!-- membrane label -->
  <line x1="320" y1="278" x2="320" y2="296" stroke="currentColor" stroke-width="1.6"/>
  <text x="332" y="296" class="lbl-s">semipermeable membrane</text>
  <text x="440" y="150" text-anchor="middle" class="note" style="fill:currentColor">solute particles</text>
  <text x="190" y="226" text-anchor="middle" class="note" style="fill:#28466f">solvent molecules</text>
</svg>'''},
                {"t": "formula", "tex": r"\pi = C R T = \frac{n}{V} R T", "note": r"van’t Hoff’s equation for osmotic pressure: $C$ is the molar concentration of <em>particles</em> in mol L⁻¹, $T$ in kelvin, and $R = 0.0831\ \text{L bar mol}^{-1}\text{K}^{-1}$. Note the resemblance to the ideal gas law — and that $\pi$ is measured at the solution’s own temperature, so it is especially useful for delicate molecules such as proteins."},
                {"t": "ex", "title": "Freezing point gives the molar mass", "q": r"$1.8\ \text{g}$ of glucose dissolved in $100\ \text{g}$ of water lowers the freezing point by $0.186\ \text{K}$. Find the molar mass of glucose. ($K_f$ for water $= 1.86\ \text{K kg mol}^{-1}$)", "steps": [
                    {"h": r"<b>Molality from the depression:</b> $m = \dfrac{\Delta T_f}{K_f} = \dfrac{0.186}{1.86} = 0.100\ \text{mol kg}^{-1}$."},
                    {"h": r"<b>Moles in 100 g of solvent:</b> $n = m \times 0.100\ \text{kg} = 0.0100\ \text{mol}$."},
                    {"h": r"<b>Molar mass:</b> $M = \dfrac{\text{mass}}{n} = \dfrac{1.8}{0.0100} = 180\ \text{g mol}^{-1}$."},
                ], "ans": r"$M = 180\ \text{g mol}^{-1}$, which is the molar mass of glucose, $\ce{C6H12O6}$."},
                {"t": "p", "h": r"Everything so far assumed one particle per formula unit. Ionic solids shatter that assumption: one mole of $\ce{NaCl}$ in water gives one mole of $\ce{Na+}$ and one mole of $\ce{Cl-}$ — two moles of particles. The <b>van’t Hoff factor</b> $i$ counts the particles a formula unit actually produces (or, for association, how many units club together)."},
                {"t": "formula", "tex": r"\Delta T_f = i\, K_f\, m \qquad \pi = i\, C R T \qquad i = \frac{\text{observed colligative effect}}{\text{calculated, assuming no change in particles}}", "note": r"$i > 1$: dissociation (electrolytes). $i < 1$: association (for example, dimerisation of benzoic acid in benzene). $i = 1$: no change (glucose, urea)."},
                {"t": "table", "head": ["Solute", "Particles in solution", "Expected i"], "rows": [
                    ["Glucose, urea", "unchanged molecules", "1"],
                    ["NaCl", r"$\ce{Na+ + Cl-}$", "2"],
                    ["CaCl2", r"$\ce{Ca^2+ + 2Cl-}$", "3"],
                    ["K2SO4", r"$\ce{2K+ + SO4^2-}$", "3"],
                    ["Benzoic acid in benzene", "dimer through H-bonding", "≈ 0.5"],
                ], "cap": "Ideal values, assuming complete dissociation or association. In real concentrated solutions electrostatic attraction between ions brings i a little below the ideal number."},
                {"t": "tip", "title": "Exam tip", "h": r"Whenever a question involves an electrolyte, ask first: how many particles does one formula unit give? Multiply by $i$ <b>before</b> comparing solutions. Among $0.1\ m$ solutions, $\ce{CaCl2}$ ($i = 3$) changes the boiling point three times as much as glucose ($i = 1$)."},
                {"t": "check", "q": "Equal volumes of 0.1 M aqueous solutions of glucose, NaCl, CaCl2 and urea are prepared. Assuming complete dissociation, which has the highest osmotic pressure at the same temperature?", "opts": ["Glucose", "NaCl", "CaCl2", "Urea"], "ans": 2, "why": r"$\pi = iCRT$. All have the same $C$ and $T$, so the largest $i$ wins: $\ce{CaCl2}$ gives three ions per formula unit ($i = 3$), against 2 for NaCl and 1 for glucose or urea."},
            ],
        },
        {
            "id": "in-real-life",
            "kicker": "1.5",
            "title": "Where this shows up",
            "blocks": [
                {"t": "p", "h": r"None of this stays in the flask. <b>Normal saline</b> dripped into a vein is 0.9% (w/v) NaCl precisely because that concentration is isotonic with blood: it has the same osmotic pressure, so red blood cells neither swell nor shrivel. Give a patient pure water instead and water rushes into the cells by osmosis until they burst — haemolysis. Put them in very salty water and they crenate as water leaves."},
                {"t": "p", "h": r"Salt spread on roads in winter works through freezing-point depression: a solution of salt in the thin film of water on the ice freezes at a lower temperature than pure water, so ice melts and refuses to re-form until the temperature drops further. Antifreeze in a car radiator, ethylene glycol, does the same job plus one more — it raises the boiling point, widening the temperature range in which the coolant stays liquid. And when you salt a cut raw mango, the salt draws water out of its cells through the cell membranes, concentrating the flavour."},
                {"t": "ex", "title": "Osmotic pressure of a glucose drip", "q": r"A solution contains $1.5\ \text{g}$ of glucose ($M = 180\ \text{g mol}^{-1}$) in $100\ \text{mL}$ of solution. Calculate its osmotic pressure at $298\ \text{K}$. ($R = 0.0831\ \text{L bar mol}^{-1}\text{K}^{-1}$)", "steps": [
                    {"h": r"<b>Concentration:</b> $n = 1.5 / 180 = 8.33 \times 10^{-3}\ \text{mol}$, so $C = \dfrac{8.33 \times 10^{-3}}{0.100\ \text{L}} = 0.0833\ \text{mol L}^{-1}$."},
                    {"h": r"<b>Apply van’t Hoff:</b> $\pi = CRT = 0.0833 \times 0.0831 \times 298$."},
                    {"h": r"$\pi = 2.06\ \text{bar}$ (glucose does not dissociate, so $i = 1$)."},
                ], "ans": r"$\pi \approx 2.1\ \text{bar}$. This is why large molecules such as proteins are weighed by osmotic pressure: the measurement is sensitive even to tiny concentrations."},
                {"t": "warn", "title": "Common slip", "h": r"In $\pi = CRT$, $T$ must be in kelvin and $C$ is the concentration of <b>particles</b>. For $\ce{NaCl}$, use $2C$; for $\ce{CaCl2}$, use $3C$. Forgetting $i$ is the single most common lost mark in this chapter."},
                {"t": "recall", "q": "Why does a red blood cell burst when placed in pure water, but stay intact in 0.9% NaCl?", "a": r"Pure water is hypotonic relative to the cell contents, so water moves into the cell by osmosis and the membrane eventually bursts (haemolysis). 0.9% NaCl is isotonic with blood — the osmotic pressures match, so there is no net flow of water."},
            ],
        },
    ],
    "recap": [
        {"term": "Solution", "text": "A homogeneous mixture; <b>like dissolves like</b>. Molality and mole fraction are mass/mole based and immune to temperature; molarity is not."},
        {"term": "Henry’s law", "text": r"$p = K_H x$: solubility of a gas in a liquid grows with pressure and falls with temperature."},
        {"term": "Raoult’s law", "text": r"$p_A = p_A^\circ x_A$. For a non-volatile solute, $(p^\circ - p)/p^\circ = x_{\text{solute}}$."},
        {"term": "Deviations", "text": "Positive deviation when A–B forces are weaker (ethanol + acetone, hexane); negative when stronger (chloroform + acetone, via H-bonding)."},
        {"term": "Colligative properties", "text": r"$\Delta T_b = iK_b m$, $\Delta T_f = iK_f m$, $\pi = iCRT$, and relative lowering of vapour pressure. They depend on the number of particles."},
        {"term": "van’t Hoff factor", "text": r"$i > 1$ for dissociation ($\ce{NaCl} \to 2$), $i < 1$ for association (benzoic acid in benzene $\to$ 0.5), $i = 1$ for non-electrolytes."},
    ],
    "bank": {
        "mcq": [
            {"q": "Which of the following pairs forms an ideal solution?", "opts": ["Benzene and toluene", "Ethanol and acetone", "Chloroform and acetone", "Water and nitric acid"], "ans": 0, "why": "Benzene and toluene are similar aromatic hydrocarbons with nearly identical intermolecular forces, so Raoult’s law holds over the whole range. The other pairs show positive (ethanol–acetone) or negative (chloroform–acetone, water–nitric acid) deviations."},
            {"q": r"A 0.1 molal aqueous solution of $\ce{NaCl}$ freezes at a temperature lower than $0^\circ\text{C}$ by about (assume complete dissociation, $K_f = 1.86\ \text{K kg mol}^{-1}$):", "opts": ["0.093 K", "0.186 K", "1.86 K", "0.372 K"], "ans": 3, "why": r"$\Delta T_f = i K_f m = 2 \times 1.86 \times 0.1 = 0.372\ \text{K}$. Each formula unit gives two ions."},
            {"q": "A solution of chloroform and acetone shows negative deviation from Raoult’s law because:", "opts": ["Acetone–chloroform attractions are weaker than the pure-liquid attractions", "Chloroform and acetone form hydrogen bonds with each other", "Mixing the two liquids absorbs heat", "Chloroform is non-polar and cannot mix with acetone"], "ans": 1, "why": "The acidic hydrogen of chloroform bonds to the carbonyl oxygen of acetone. Stronger A–B attractions hold molecules in the liquid, lowering vapour pressure and releasing heat."},
            {"q": "The solubility of a gas in a liquid generally increases with:", "opts": ["Rise in temperature", "Fall in pressure", "Rise in pressure", "Addition of a non-volatile solute"], "ans": 2, "why": "By Henry’s law, solubility is proportional to the partial pressure of the gas at constant temperature. Dissolution of a gas is exothermic, so heating decreases solubility."},
            {"q": r"Which aqueous solution has the highest boiling point? (All are $0.1\ \text{mol kg}^{-1}$; assume complete dissociation.)", "opts": ["Glucose", "NaCl", "CaCl2", "Urea"], "ans": 2, "why": r"$\Delta T_b = iK_bm$. $\ce{CaCl2}$ gives three particles per formula unit ($i = 3$), more than NaCl (2) or glucose and urea (1), so its boiling point is raised the most."},
        ],
        "ar": [
            {"assertion": "Adding a non-volatile solute lowers the vapour pressure of a solvent.", "reason": "Solute particles at the surface reduce the fraction of the surface available to escaping solvent molecules.", "ans": 0, "why": "Both statements are true and the reason correctly explains the assertion. This is the molecular picture behind Raoult’s law."},
            {"assertion": "Benzoic acid dissolved in benzene has a van’t Hoff factor of about 0.5.", "reason": "Benzoic acid molecules dimerise in benzene through hydrogen bonding, halving the number of particles.", "ans": 0, "why": r"Each dimer contains two acid molecules, so one formula unit contributes half a particle: $i \approx 0.5$."},
        ],
        "vsa": [
            {"q": "Define molality. Why is it preferred over molarity in calculations involving colligative properties?", "a": r"Molality is the number of moles of solute per kilogram of solvent: $m = n_{\text{solute}} / w_{\text{solvent (kg)}}$. It is based on masses, which do not change with temperature, whereas molarity is based on the volume of solution, which expands or contracts on heating or cooling."},
            {"q": "State Raoult’s law for a solution containing two volatile liquids.", "a": r"The partial vapour pressure of each component is directly proportional to its mole fraction in the solution at constant temperature: $p_A = p_A^\circ x_A$ and $p_B = p_B^\circ x_B$. The total vapour pressure is $p_A + p_B$."},
            {"q": r"What is the van’t Hoff factor of $\ce{K2SO4}$ in water assuming complete dissociation? Justify briefly.", "a": r"$i = 3$. Each formula unit dissociates to give two $\ce{K+}$ ions and one $\ce{SO4^2-}$ ion, so three particles per formula unit."},
        ],
        "sa": [
            {"q": "Explain why the boiling point of a solution containing a non-volatile solute is higher than that of the pure solvent.", "a": r"A non-volatile solute lowers the vapour pressure of the solvent. A liquid boils when its vapour pressure equals the external (atmospheric) pressure. Because the solution’s vapour pressure is lower at every temperature, it must be heated to a higher temperature to reach atmospheric pressure. The elevation is $\Delta T_b = iK_bm$."},
            {"q": "Distinguish between ideal and non-ideal solutions, giving one example of each.", "a": r"<b>Ideal solution:</b> obeys Raoult’s law over the whole concentration range, $\Delta H_{\text{mix}} = 0$, $\Delta V_{\text{mix}} = 0$, and A–B interactions are similar in strength to A–A and B–B interactions. Example: benzene + toluene. <b>Non-ideal solution:</b> does not obey Raoult’s law over the whole range; $\Delta H_{\text{mix}}$ and $\Delta V_{\text{mix}}$ are not zero because A–B interactions differ from like interactions. Example: ethanol + acetone (positive deviation) or chloroform + acetone (negative deviation)."},
            {"q": r"Calculate the freezing point of a 5% (by mass) aqueous solution of glucose ($M = 180\ \text{g mol}^{-1}$). $K_f$ for water $= 1.86\ \text{K kg mol}^{-1}$.", "a": r"In 100 g of solution there are 5 g of glucose and 95 g of water. Moles of glucose $= 5/180 = 0.0278\ \text{mol}$. Molality $= 0.0278 / 0.095\ \text{kg} = 0.292\ \text{mol kg}^{-1}$. $\Delta T_f = K_f m = 1.86 \times 0.292 = 0.544\ \text{K}$. Freezing point $= 0^\circ\text{C} - 0.544^\circ\text{C} = -0.544^\circ\text{C}$ (about 272.6 K)."},
        ],
        "la": [
            {"q": r"(a) State Raoult’s law for a solution containing a non-volatile solute and derive the relation for relative lowering of vapour pressure. (b) What are colligative properties? Name all four.", "a": r"(a) For a non-volatile solute, Raoult’s law states that the vapour pressure of the solution is the vapour pressure of the pure solvent multiplied by its mole fraction: $p = p^\circ x_{\text{solvent}}$. Since $x_{\text{solvent}} = 1 - x_{\text{solute}}$, $p = p^\circ(1 - x_{\text{solute}})$, so $p^\circ - p = p^\circ x_{\text{solute}}$ and therefore $(p^\circ - p)/p^\circ = x_{\text{solute}}$. (b) Colligative properties are properties of dilute solutions that depend only on the number of solute particles and not on their nature. They are: relative lowering of vapour pressure, elevation of boiling point, depression of freezing point, and osmotic pressure."},
            {"q": r"6.0 g of urea ($M = 60\ \text{g mol}^{-1}$) is dissolved in 100 g of water. (a) Calculate the boiling point of the solution ($K_b = 0.512\ \text{K kg mol}^{-1}$). (b) Explain in terms of vapour pressure why the boiling point rises. (c) What would the boiling point be if 6.0 g of NaCl were used instead of urea, assuming complete dissociation? ($M_{\ce{NaCl}} = 58.5\ \text{g mol}^{-1}$)", "a": r"(a) Moles of urea $= 6.0/60 = 0.100\ \text{mol}$; molality $= 0.100/0.100\ \text{kg} = 1.00\ \text{mol kg}^{-1}$. $\Delta T_b = K_bm = 0.512 \times 1.00 = 0.512\ \text{K}$; boiling point $= 100.51^\circ\text{C}$. (b) The solute lowers the solvent’s vapour pressure, so the solution must be heated above the solvent’s normal boiling point before its vapour pressure reaches atmospheric pressure. (c) Moles of NaCl $= 6.0/58.5 = 0.103\ \text{mol}$; molality $= 1.03\ \text{mol kg}^{-1}$. With $i = 2$: $\Delta T_b = 2 \times 0.512 \times 1.03 = 1.05\ \text{K}$; boiling point $= 101.05^\circ\text{C}$."},
        ],
        "cb": [
            {"title": "Normal saline", "intro": r"A 0.9% (w/v) aqueous solution of $\ce{NaCl}$ is used as normal saline for intravenous drips. Assume complete dissociation ($M_{\ce{NaCl}} = 58.5\ \text{g mol}^{-1}$; $R = 0.0831\ \text{L bar mol}^{-1}\text{K}^{-1}$).", "parts": [
                {"q": r"Express 0.9% (w/v) NaCl in mol L⁻¹.", "a": r"$0.9\%\ \text{(w/v)}$ means $0.9\ \text{g}$ per $100\ \text{mL}$, i.e. $9.0\ \text{g L}^{-1}$. Moles per litre $= 9.0/58.5 = 0.154\ \text{mol L}^{-1}$.", "m": 1},
                {"q": r"Calculate the osmotic pressure of normal saline at body temperature, 310 K.", "a": r"$\pi = iCRT = 2 \times 0.154 \times 0.0831 \times 310 = 7.93\ \text{bar}$ (about 7.9 bar). The factor $i = 2$ accounts for $\ce{Na+}$ and $\ce{Cl-}$.", "m": 2},
                {"q": "Why must an intravenous fluid be isotonic with blood?", "a": "If it were hypotonic (lower osmotic pressure), water would enter the red blood cells and burst them; if hypertonic, water would leave the cells and they would shrink. An isotonic fluid has the same osmotic pressure as blood, so there is no net movement of water.", "m": 1},
            ]},
        ],
    },
}


from content.chapters.deep.c01 import EXTRA as _AUTO_EXTRA

CHAPTER["sections"].extend(_AUTO_EXTRA)
