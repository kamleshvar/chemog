CHAPTER = {
    "slug": "chemical-kinetics",
    "number": 3,
    "unit_label": "Unit III",
    "title": "Chemical Kinetics",
    "marks": 8,
    "minutes": 18,
    "accent": "#c2410c",
    "tagline": "A reaction can be thermodynamically eager and still stand still for years. Kinetics is the study of how fast it actually goes — and what we can do to hurry it up.",
    "emblem": r'''
<svg viewBox="0 0 240 240" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="A reaction coordinate rising to a peak and falling to products, with a clock beside it">
  <circle cx="120" cy="122" r="104" fill="rgba(255,255,255,0.10)" stroke="rgba(255,255,255,0.55)" stroke-width="2" stroke-dasharray="4 8"/>
  <path d="M40 174 C70 174 78 88 112 88 C146 88 150 138 200 138" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round"/>
  <path d="M112 88 C138 88 150 62 178 62" fill="none" stroke="#e6ff4d" stroke-width="3.5" stroke-dasharray="7 6" stroke-linecap="round"/>
  <line x1="40" y1="174" x2="200" y2="174" stroke="rgba(255,255,255,0.7)" stroke-width="2"/>
  <circle cx="112" cy="88" r="6" fill="#e6ff4d"/>
  <text x="112" y="70" text-anchor="middle" font-family="Instrument Sans, sans-serif" font-size="12" font-weight="700" fill="#e6ff4d">Ea</text>
  <circle cx="196" cy="52" r="28" fill="rgba(15,27,45,0.28)" stroke="#fff" stroke-width="2.5"/>
  <circle cx="196" cy="52" r="3" fill="#fff"/>
  <path d="M196 52 V36 M196 52 L207 58" stroke="#fff" stroke-width="3" stroke-linecap="round"/>
  <path d="M42 46 l4 9 9 4 -9 4 -4 9 -4 -9 -9 -4 9 -4 z" fill="#e6ff4d"/>
  <path d="M52 126 l3 6 6 3 -6 3 -3 6 -3 -6 -6 -3 6 -3 z" fill="rgba(255,255,255,0.8)"/>
</svg>''',
    "hook": [
        r"A diamond is not forever, but it is patient. At room temperature the conversion of diamond to graphite is thermodynamically favourable, yet the gem in a ring will outlast the ring, the wearer and several civilisations. Thermodynamics says <em>whether</em> a reaction can happen; it says nothing about <em>how quickly</em>. That is the business of chemical kinetics.",
        r"Kinetics asks practical questions. How long will a medicine stay potent? Why does food spoil faster in summer? How does a catalytic converter clean exhaust before it leaves the tailpipe? The answers come from measuring concentrations against time, extracting a rate law, and then linking the rate constant to temperature and activation energy.",
    ],
    "objectives": [
        "express the rate of a reaction using changes in concentration, and distinguish average from instantaneous rate",
        "determine the rate law and order of a reaction from experimental data, and distinguish order from molecularity",
        "integrate the rate law for zero- and first-order reactions, and use half-life to solve problems",
        "explain the effect of temperature and a catalyst on rate using collision theory and the Arrhenius equation",
        "interpret simple reaction mechanisms, identify the rate-determining step, and recognise pseudo-first-order reactions",
    ],
    "sections": [
        {
            "id": "measuring-rate",
            "kicker": "3.1",
            "title": "How fast? Measuring the rate of a reaction",
            "blocks": [
                {"t": "lead", "h": r"The <b>rate of a reaction</b> is the change in concentration of a reactant or product per unit time. For the simple reaction $\ce{R -> P}$, the rate can be written as the disappearance of $\ce{R}$ or the appearance of $\ce{P}$: $-\Delta[\ce{R}]/\Delta t = \Delta[\ce{P}]/\Delta t$. The minus sign makes the rate positive, because a reactant concentration falls."},
                {"t": "p", "h": r"Concentration is measured in $\text{mol L}^{-1}$ and time in seconds, so rate carries the unit $\text{mol L}^{-1}\text{s}^{-1}$. For a general balanced equation $\ce{aA + bB -> cC + dD}$, the species disappear and appear at different rates. Dividing each change by its stoichiometric coefficient gives one number for the whole reaction."},
                {"t": "formula", "tex": r"\text{Rate} = -\frac{1}{a}\frac{\Delta[\ce{A}]}{\Delta t} = -\frac{1}{b}\frac{\Delta[\ce{B}]}{\Delta t} = +\frac{1}{c}\frac{\Delta[\ce{C}]}{\Delta t} = +\frac{1}{d}\frac{\Delta[\ce{D}]}{\Delta t}", "note": r"Always divide by the coefficient in the <em>balanced</em> equation. For $\ce{2A -> products}$, the rate is $-\frac{1}{2}\Delta[\ce{A}]/\Delta t$, not $-\Delta[\ce{A}]/\Delta t$."},
                {"t": "fig", "cap": r"Average and instantaneous rate. The average rate over an interval is the slope of the chord joining two points on the concentration–time curve. The instantaneous rate at a particular moment is the slope of the tangent at that point; because [R] is falling, the slope is negative and the rate is its negative.", "svg": r'''<svg class="fg" viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Concentration of reactant against time with a secant for average rate and a tangent for instantaneous rate">
  <g class="g-grid">
    <line x1="96" y1="80" x2="590" y2="80"/><line x1="96" y1="140" x2="590" y2="140"/><line x1="96" y1="200" x2="590" y2="200"/><line x1="96" y1="260" x2="590" y2="260"/>
    <line x1="196" y1="54" x2="196" y2="286"/><line x1="296" y1="54" x2="296" y2="286"/><line x1="396" y1="54" x2="396" y2="286"/><line x1="496" y1="54" x2="496" y2="286"/><line x1="590" y1="54" x2="590" y2="286"/>
  </g>
  <path d="M96 54 V286 H590" class="thin"/>
  <path d="M110 80 C170 110 180 142 220 162 C270 188 300 200 360 222 C420 242 480 254 566 261" fill="none" stroke="var(--accent)" stroke-width="3.4" stroke-linecap="round"/>
  <line x1="140" y1="113" x2="340" y2="223" class="dash" opacity="0.75"/>
  <line x1="140" y1="96" x2="250" y2="195" stroke="currentColor" stroke-width="2" stroke-dasharray="10 7" opacity="0.8"/>
  <circle cx="190" cy="141" r="5" fill="var(--hi)" stroke="currentColor" stroke-width="1.6"/>
  <circle cx="286" cy="194" r="5" fill="var(--hi)" stroke="currentColor" stroke-width="1.6"/>
  <circle cx="190" cy="141" r="12" fill="none" stroke="currentColor" stroke-width="1.4" opacity="0.55"/>
  <text x="200" y="132" class="tiny">t₁</text>
  <text x="296" y="187" class="tiny">t₂</text>
  <text x="206" y="248" class="note">average rate</text>
  <line x1="222" y1="238" x2="258" y2="195" class="thin" opacity="0.6"/>
  <text x="360" y="128" class="note">instantaneous rate</text>
  <text x="360" y="145" class="tiny">tangent at t₁</text>
  <line x1="352" y1="134" x2="256" y2="184" class="thin" opacity="0.6"/>
  <text x="104" y="44" class="lbl">[R]</text>
  <text x="580" y="314" text-anchor="end" class="lbl">time</text>
  <text x="96" y="314" class="tiny">0</text>
</svg>'''},
                {"t": "p", "h": r"The <b>average rate</b> smooths over an interval and is easy to measure: titrate or monitor a sample at two times. The <b>instantaneous rate</b> is the rate at one instant and is found from the tangent to the curve. As the reaction proceeds, reactant molecules become scarcer, collisions become less frequent, and the rate normally falls. A rate that stayed constant would be unusual — it happens for zero-order reactions, which we meet in section 3.3."},
                {"t": "p", "h": r"Four things change the rate of a reaction: the <b>concentration</b> of the reactants (or pressure, for gases), the <b>temperature</b>, the presence of a <b>catalyst</b>, and the <b>surface area</b> of a solid reactant. Concentration and surface area change how often particles meet; temperature changes how energetic the collisions are; a catalyst changes the route the reaction takes."},
                {"t": "ex", "title": "Average rate with a stoichiometric coefficient", "q": r"For $\ce{2A -> products}$, the concentration of A falls from $0.50\ \text{mol L}^{-1}$ to $0.40\ \text{mol L}^{-1}$ in $10\ \text{min}$. Calculate the average rate of the reaction in $\text{mol L}^{-1}\text{min}^{-1}$ and in $\text{mol L}^{-1}\text{s}^{-1}$.", "steps": [
                    {"h": r"<b>Change in concentration:</b> $\Delta[\ce{A}] = 0.40 - 0.50 = -0.10\ \text{mol L}^{-1}$."},
                    {"h": r"<b>Divide by the coefficient:</b> the rate is $-\frac{1}{2}\dfrac{\Delta[\ce{A}]}{\Delta t} = -\frac{1}{2}\left(\dfrac{-0.10}{10}\right)$."},
                    {"h": r"<b>Evaluate:</b> $5.0 \times 10^{-3}\ \text{mol L}^{-1}\text{min}^{-1}$."},
                    {"h": r"<b>Convert to seconds:</b> divide by 60, giving $8.3 \times 10^{-5}\ \text{mol L}^{-1}\text{s}^{-1}$."},
                ], "ans": r"$5.0 \times 10^{-3}\ \text{mol L}^{-1}\text{min}^{-1} = 8.3 \times 10^{-5}\ \text{mol L}^{-1}\text{s}^{-1}$."},
                {"t": "check", "q": r"For $\ce{N2(g) + 3H2(g) -> 2NH3(g)}$, the rate of disappearance of $\ce{H2}$ is $1.5 \times 10^{-3}\ \text{mol L}^{-1}\text{s}^{-1}$. What is the rate of the reaction?", "opts": [r"$1.5 \times 10^{-3}\ \text{mol L}^{-1}\text{s}^{-1}$", r"$4.5 \times 10^{-3}\ \text{mol L}^{-1}\text{s}^{-1}$", r"$5.0 \times 10^{-4}\ \text{mol L}^{-1}\text{s}^{-1}$", r"$1.0 \times 10^{-3}\ \text{mol L}^{-1}\text{s}^{-1}$"], "ans": 2, "why": r"The rate is $-\frac{1}{3}\Delta[\ce{H2}]/\Delta t$ because the coefficient of $\ce{H2}$ is 3. Dividing $1.5 \times 10^{-3}$ by 3 gives $5.0 \times 10^{-4}\ \text{mol L}^{-1}\text{s}^{-1}$."},
            ],
        },
        {
            "id": "rate-law-order",
            "kicker": "3.2",
            "title": "Rate law, order and molecularity",
            "blocks": [
                {"t": "p", "h": r"The rate usually depends on concentration, but not always in the way the balanced equation suggests. The <b>rate law</b> is the experimentally found expression that links rate to concentration. For $\ce{aA + bB -> cC + dD}$ it is written $\text{rate} = k[\ce{A}]^x[\ce{B}]^y$. The powers $x$ and $y$ are the <b>orders</b> with respect to A and B, and their sum $x+y$ is the <b>overall order</b>. The constant $k$ is the <b>rate constant</b> — the rate when every concentration in the rate law is 1 M."},
                {"t": "formula", "tex": r"\text{rate} = k[\ce{A}]^x[\ce{B}]^y \qquad \text{overall order} = x + y", "note": r"The exponents $x$ and $y$ must be found by experiment. They may be 0, 1, 2, a fraction, or negative, and they are <em>not</em> generally the coefficients $a$ and $b$."},
                {"t": "p", "h": r"<b>Order</b> is an experimental quantity. <b>Molecularity</b> is a theoretical count: the number of reactant species that collide in a single elementary step. An elementary reaction is one that happens in one step, exactly as written. For an elementary step, the rate law can be written from the stoichiometry, and the order equals the molecularity. For a multi-step reaction, that shortcut fails — only the slow step controls the rate."},
                {"t": "table", "head": ["Order", "Rate law", "Units of $k$", "Example"], "rows": [
                    ["0", r"$\text{rate} = k$", r"$\text{mol L}^{-1}\text{s}^{-1}$", "Decomposition of ammonia on platinum"],
                    ["1", r"$\text{rate} = k[\ce{A}]$", r"$\text{s}^{-1}$", "Radioactive decay; hydrolysis of sucrose"],
                    ["2", r"$\text{rate} = k[\ce{A}]^2$", r"$\text{mol}^{-1}\text{L s}^{-1}$", r"Formation of $\ce{NO2}$ from $\ce{NO}$ and $\ce{O2}$"],
                    ["3", r"$\text{rate} = k[\ce{A}]^3$", r"$\text{mol}^{-2}\text{L}^2\text{s}^{-1}$", r"$2\ce{NO} + \ce{O2} \to 2\ce{NO2}$ (observed)"],
                    ["$n$", r"$\text{rate} = k[\ce{A}]^n$", r"$\text{mol}^{1-n}\text{L}^{n-1}\text{s}^{-1}$", "General case"],
                ], "cap": r"The units of $k$ follow from rearranging the rate law. For an $n$th-order reaction, $k$ has units $\text{mol}^{1-n}\text{L}^{n-1}\text{s}^{-1}$."},
                {"t": "table", "head": ["", "Order", "Molecularity"], "rows": [
                    ["Meaning", "Sum of the concentration powers in the experimental rate law", "Number of species colliding in one elementary step"],
                    ["How found", "Experiment", "From the balanced equation of an elementary step"],
                    ["Allowed values", "Zero, whole numbers or fractions", "A positive whole number; never zero"],
                    ["Applies to", "Elementary and complex reactions", "Only elementary reactions"],
                    ["Example", r"For $\text{rate}=k[\ce{A}]^{1/2}[\ce{B}]^{3/2}$, order $=2$", r"$\ce{NO + O3 -> NO2 + O2}$ is bimolecular"],
                ], "cap": "Order and molecularity often have the same numerical value for an elementary step, but they are different ideas. A complex reaction can have a fractional order and no single molecularity."},
                {"t": "p", "h": r"Initial-rate data are the standard way to find orders. Run the reaction several times, changing one concentration at a time, and compare the initial rates. If doubling [A] doubles the rate, the order in A is 1. If doubling [A] quadruples the rate, it is 2. If the rate does not change, it is 0."},
                {"t": "table", "head": ["Experiment", r"$[\ce{A}]_0$ / M", r"$[\ce{B}]_0$ / M", r"Initial rate / $\text{mol L}^{-1}\text{s}^{-1}$"], "rows": [
                    ["1", "0.10", "0.10", r"$2.0 \times 10^{-3}$"],
                    ["2", "0.20", "0.10", r"$4.0 \times 10^{-3}$"],
                    ["3", "0.10", "0.20", r"$8.0 \times 10^{-3}$"],
                ], "cap": r"Initial-rate data for a reaction $\ce{A + B -> products}$. Compare experiments that differ in only one concentration."},
                {"t": "ex", "title": "Finding orders from initial rates", "q": r"Use the table above to find the order with respect to A, the order with respect to B, the overall order, and the rate constant.", "steps": [
                    {"h": r"<b>Order in A:</b> compare experiments 1 and 2. [B] is unchanged while [A] doubles, and the rate doubles from $2.0$ to $4.0 \times 10^{-3}$. Since $2^x = 2$, $x = 1$."},
                    {"h": r"<b>Order in B:</b> compare experiments 1 and 3. [A] is unchanged while [B] doubles, and the rate becomes four times larger. Since $2^y = 4$, $y = 2$."},
                    {"h": r"<b>Rate law:</b> $\text{rate} = k[\ce{A}][\ce{B}]^2$; overall order $= 1 + 2 = 3$."},
                    {"h": r"<b>Rate constant:</b> from experiment 1, $k = \dfrac{2.0 \times 10^{-3}}{(0.10)(0.10)^2} = 2.0\ \text{mol}^{-2}\text{L}^2\text{s}^{-1}$."},
                ], "ans": r"First order in A, second order in B, overall order 3; $k = 2.0\ \text{mol}^{-2}\text{L}^2\text{s}^{-1}$."},
                {"t": "warn", "title": "Do not read orders off the equation", "h": r"The equation $\ce{2NO + O2 -> 2NO2}$ suggests third order, and the observed rate law is indeed $\text{rate} = k[\ce{NO}]^2[\ce{O2}]$ — but that is a coincidence, not a rule. For $\ce{2N2O5 -> 4NO2 + O2}$ the reaction is first order in $\ce{N2O5}$, not second. Orders come from experiment."},
                {"t": "check", "q": r"A reaction has the rate law $\text{rate} = k[\ce{A}]^{1/2}[\ce{B}]^{3/2}$. What is its overall order?", "opts": ["1", "2", "3", "4"], "ans": 1, "why": r"Add the exponents: $\frac{1}{2} + \frac{3}{2} = 2$. The overall order is 2 even though the individual orders are fractional."},
            ],
        },
        {
            "id": "integrated-rate-laws",
            "kicker": "3.3",
            "title": "Concentration against time: integrated rate laws",
            "blocks": [
                {"t": "p", "h": r"A rate law tells us the rate at a given concentration. An <b>integrated rate law</b> tells us the concentration at a given time. Starting from the differential rate law and integrating from $t = 0$ to $t$, we get a different equation for each order. The two you must know are zero order and first order."},
                {"t": "formula", "tex": r"\text{Zero order:}\quad [\ce{R}] = [\ce{R}]_0 - kt \qquad k = \frac{[\ce{R}]_0 - [\ce{R}]}{t}", "note": "A plot of [R] against $t$ is a straight line with slope $-k$ and intercept $[\\ce{R}]_0$. The concentration falls by the same amount in every equal interval of time."},
                {"t": "formula", "tex": r"\text{First order:}\quad \ln[\ce{R}] = \ln[\ce{R}]_0 - kt \qquad k = \frac{2.303}{t}\log\frac{[\ce{R}]_0}{[\ce{R}]}", "note": "A plot of $\\ln[\\ce{R}]$ against $t$ is a straight line with slope $-k$. Equivalently, a plot of $\\log[\\ce{R}]$ against $t$ has slope $-k/2.303$."},
                {"t": "fig", "cap": r"The two characteristic plots. For a zero-order reaction (left), [R] falls linearly with time. For a first-order reaction (right), [R] falls exponentially, but $\ln[\ce{R}]$ falls linearly. A straight-line test is therefore the simplest way to decide the order.", "svg": r'''<svg class="fg" viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Two graphs comparing zero-order and first-order kinetics">
  <g class="g-grid" opacity="0.75">
    <line x1="66" y1="100" x2="288" y2="100"/><line x1="66" y1="160" x2="288" y2="160"/><line x1="66" y1="220" x2="288" y2="220"/>
    <line x1="352" y1="100" x2="574" y2="100"/><line x1="352" y1="160" x2="574" y2="160"/><line x1="352" y1="220" x2="574" y2="220"/>
  </g>
  <g class="thin">
    <path d="M66 54 V282 H288"/><path d="M352 54 V282 H574"/>
  </g>
  <line x1="82" y1="74" x2="270" y2="240" stroke="var(--accent)" stroke-width="3.4" stroke-linecap="round"/>
  <line x1="368" y1="74" x2="556" y2="240" stroke="var(--accent)" stroke-width="3.4" stroke-linecap="round"/>
  <text x="70" y="46" class="lbl">[R]</text>
  <text x="70" y="312" class="tiny">0</text>
  <text x="278" y="312" text-anchor="end" class="lbl">time</text>
  <text x="356" y="46" class="lbl">ln [R]</text>
  <text x="356" y="312" class="tiny">0</text>
  <text x="566" y="312" text-anchor="end" class="lbl">time</text>
  <text x="172" y="294" text-anchor="middle" class="lbl">zero order</text>
  <text x="460" y="294" text-anchor="middle" class="lbl">first order</text>
  <text x="188" y="108" class="note">slope = −k</text>
  <text x="472" y="108" class="note">slope = −k</text>
  <text x="204" y="266" text-anchor="middle" class="tiny">[R] = [R]₀ − kt</text>
  <text x="496" y="266" text-anchor="middle" class="tiny">ln[R] = ln[R]₀ − kt</text>
</svg>'''},
                {"t": "p", "h": r"The <b>half-life</b> $t_{1/2}$ is the time for half of the reactant to be used up. Put $[\ce{R}] = [\ce{R}]_0/2$ into each integrated law. For a zero-order reaction the result still contains $[\ce{R}]_0$, so the half-life grows as the starting concentration grows. For a first-order reaction the initial concentration cancels, so the half-life is a constant — a fingerprint of first-order behaviour."},
                {"t": "formula", "tex": r"\text{Zero order:}\quad t_{1/2} = \frac{[\ce{R}]_0}{2k} \qquad\qquad \text{First order:}\quad t_{1/2} = \frac{0.693}{k}", "note": r"After $n$ half-lives a first-order reaction has $1/2^n$ of its reactant left. A first-order reaction never reaches 100% completion in finite time."},
                {"t": "ex", "title": "First-order concentration and half-life", "q": r"A first-order reaction has $k = 2.0 \times 10^{-2}\ \text{s}^{-1}$. If the initial concentration of A is $1.0\ \text{mol L}^{-1}$, find [A] after $100\ \text{s}$ and the half-life of the reaction.", "steps": [
                    {"h": r"<b>Integrated law:</b> $\ln[\ce{A}] = \ln[\ce{A}]_0 - kt$."},
                    {"h": r"<b>Substitute:</b> $\ln[\ce{A}] = \ln(1.0) - (2.0 \times 10^{-2})(100) = -2.00$."},
                    {"h": r"<b>Exponentiate:</b> $[\ce{A}] = e^{-2.00} = 0.135\ \text{mol L}^{-1}$."},
                    {"h": r"<b>Half-life:</b> $t_{1/2} = 0.693/k = 0.693/(2.0 \times 10^{-2}) = 34.7\ \text{s}$."},
                ], "ans": r"$[\ce{A}] = 0.135\ \text{mol L}^{-1}$; $t_{1/2} = 34.7\ \text{s}$."},
                {"t": "p", "h": r"Radioactive decay is the cleanest first-order reaction there is. Each nucleus decays independently, so the number of nuclei falls exponentially. Carbon-14 dating uses the constant half-life of $5730$ years: a sample with 80% of the living-tree activity is $t = \dfrac{2.303}{k}\log\dfrac{100}{80}$ old, with $k = 0.693/5730\ \text{year}^{-1}$."},
                {"t": "check", "q": "The half-life of a first-order reaction is 10 minutes. What fraction of the reactant remains after 30 minutes?", "opts": ["One half", "One quarter", "One sixth", "One eighth"], "ans": 3, "why": r"Thirty minutes is three half-lives. Each half-life halves what is left: $1/2 \times 1/2 \times 1/2 = 1/8$ remains."},
            ],
        },
        {
            "id": "temperature-and-catalysts",
            "kicker": "3.4",
            "title": "Temperature, activation energy and catalysts",
            "blocks": [
                {"t": "p", "h": r"Raising the temperature makes almost every reaction faster. The reason is not mainly that molecules collide more often — that effect is small. The big effect is that a larger fraction of collisions carries enough energy to cross the <b>activation energy</b> barrier, $E_a$. Only molecules with energy at least $E_a$ can pass through the unstable <b>activated complex</b> at the top of the barrier and become products."},
                {"t": "fig", "cap": r"Energy profile for an exothermic reaction. The reactants must climb an activation barrier $E_a$ before they can fall to the products. The activated complex at the peak is unstable and short-lived. The difference between reactant and product energies is $\Delta H$, which is negative here.", "svg": r'''<svg class="fg" viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Energy profile for an exothermic reaction showing activation energy and activated complex">
  <g class="g-grid">
    <line x1="80" y1="80" x2="590" y2="80"/><line x1="80" y1="140" x2="590" y2="140"/><line x1="80" y1="200" x2="590" y2="200"/><line x1="80" y1="260" x2="590" y2="260"/>
  </g>
  <path d="M80 54 V286 H590" class="thin"/>
  <path d="M96 226 C146 226 172 96 260 96 C330 96 342 176 390 176 C436 176 470 214 556 214" fill="none" stroke="var(--accent)" stroke-width="3.6" stroke-linecap="round"/>
  <line x1="84" y1="226" x2="556" y2="226" class="dash" opacity="0.5"/>
  <line x1="256" y1="226" x2="256" y2="96" class="thin" opacity="0.85"/>
  <path d="M256 104 l-5 10 h10 z M256 218 l-5 -10 h10 z" fill="currentColor" opacity="0.85"/>
  <circle cx="260" cy="96" r="6" fill="var(--hi)" stroke="currentColor" stroke-width="1.6"/>
  <text x="104" y="248" class="lbl">reactants</text>
  <text x="540" y="238" text-anchor="end" class="lbl">products</text>
  <text x="270" y="86" class="lbl">activated complex</text>
  <text x="270" y="164" class="note">E<sub>a</sub></text>
  <text x="82" y="46" class="lbl">energy</text>
  <text x="566" y="314" text-anchor="end" class="lbl">reaction coordinate</text>
  <line x1="516" y1="214" x2="516" y2="226" class="thin" opacity="0.9"/>
  <path d="M516 213 l-4 8 h8 z M516 227 l-4 -8 h8 z" fill="currentColor" opacity="0.9"/>
  <text x="528" y="224" class="tiny">ΔH</text>
</svg>'''},
                {"t": "p", "h": r"The <b>Arrhenius equation</b> puts this picture into algebra. The rate constant grows exponentially with temperature and falls exponentially with activation energy. Taking logarithms gives a straight line when $\ln k$ is plotted against $1/T$; the slope is $-E_a/R$. This plot is how $E_a$ is measured."},
                {"t": "formula", "tex": r"k = A\,e^{-E_a/RT} \qquad \ln k = \ln A - \frac{E_a}{RT} \qquad \log\frac{k_2}{k_1} = \frac{E_a}{2.303R}\left(\frac{T_2 - T_1}{T_1T_2}\right)", "note": r"$A$ is the frequency factor (related to collision frequency and orientation), $E_a$ is in $\text{J mol}^{-1}$ when $R = 8.314\ \text{J K}^{-1}\text{mol}^{-1}$, and $T$ is in kelvin. The last form compares two temperatures."},
                {"t": "fig", "cap": r"Maxwell–Boltzmann distribution of molecular energies at two temperatures. Raising the temperature shifts the curve to the right and, more importantly, increases the area under the curve beyond $E_a$ (shaded). That fraction is roughly doubled for many reactions by a 10 K rise.", "svg": r'''<svg class="fg" viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Maxwell-Boltzmann energy distributions at two temperatures with activation energy marked">
  <g class="g-grid">
    <line x1="86" y1="90" x2="600" y2="90"/><line x1="86" y1="150" x2="600" y2="150"/><line x1="86" y1="210" x2="600" y2="210"/><line x1="86" y1="270" x2="600" y2="270"/>
  </g>
  <path d="M86 54 V286 H600" class="thin"/>
  <path d="M92 270 C120 140 160 86 220 86 C300 86 380 210 500 258 C540 270 580 272 592 274" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-dasharray="9 7"/>
  <path d="M92 270 C140 100 198 58 270 74 C360 94 448 222 560 264 C574 269 588 272 592 274" fill="none" stroke="var(--accent)" stroke-width="3.4" stroke-linecap="round"/>
  <path d="M474 270 L474 236 C506 246 538 258 560 263 L560 270 Z" fill="var(--hi)" opacity="0.75"/>
  <line x1="474" y1="54" x2="474" y2="286" class="dash" opacity="0.8"/>
  <text x="482" y="82" class="lbl">Ea</text>
  <text x="146" y="198" class="note">T₁ (lower)</text>
  <text x="332" y="128" class="note" style="fill:var(--accent)">T₂ (higher)</text>
  <text x="420" y="298" class="tiny">molecules with E ≥ Ea</text>
  <text x="92" y="46" class="lbl">number of molecules</text>
  <text x="588" y="314" text-anchor="end" class="lbl">kinetic energy</text>
</svg>'''},
                {"t": "p", "h": r"A <b>catalyst</b> increases the rate without being used up. It offers an alternative route with a lower activation energy, so a larger fraction of collisions succeeds at the same temperature. It does not change the energies of reactants or products, so it does not change $\Delta H$, $\Delta G$ or the position of equilibrium — it only helps the system reach equilibrium sooner. A catalyst lowers the barrier for the forward and reverse reactions by the same amount."},
                {"t": "ex", "title": "Activation energy from two rate constants", "q": r"The rate constant of a reaction doubles when the temperature rises from $298\ \text{K}$ to $308\ \text{K}$. Calculate $E_a$ for the reaction. ($R = 8.314\ \text{J K}^{-1}\text{mol}^{-1}$)", "steps": [
                    {"h": r"<b>Write the two-temperature Arrhenius relation:</b> $\log\dfrac{k_2}{k_1} = \dfrac{E_a}{2.303R}\left(\dfrac{T_2 - T_1}{T_1T_2}\right)$."},
                    {"h": r"<b>Insert the data:</b> $k_2/k_1 = 2$, $T_2 - T_1 = 10\ \text{K}$, $T_1T_2 = 298 \times 308 = 91\,784\ \text{K}^2$."},
                    {"h": r"<b>Rearrange:</b> $E_a = \dfrac{0.3010 \times 2.303 \times 8.314 \times 91\,784}{10}$."},
                    {"h": r"<b>Evaluate:</b> $E_a = 5.29 \times 10^4\ \text{J mol}^{-1} = 52.9\ \text{kJ mol}^{-1}$."},
                ], "ans": r"$E_a \approx 5.3 \times 10^4\ \text{J mol}^{-1} = 53\ \text{kJ mol}^{-1}$."},
                {"t": "tip", "title": "The rule of thumb", "h": r"For many reactions near room temperature, a 10 K rise multiplies the rate constant by about 2. That is not a law — it is a useful estimate that follows from a typical $E_a$ of roughly $50\ \text{kJ mol}^{-1}$. Always use the Arrhenius equation when data are given."},
                {"t": "check", "q": "A catalyst speeds up a reaction because it", "opts": ["raises the activation energy", "lowers the activation energy", "increases the enthalpy change", "shifts the equilibrium to the right"], "ans": 1, "why": r"A catalyst provides an alternative pathway with a lower activation energy. It does not change $\Delta H$ or the equilibrium constant; it only makes equilibrium arrive faster from either direction."},
            ],
        },
        {
            "id": "mechanisms",
            "kicker": "3.5",
            "title": "Mechanisms, molecularity and the slow step",
            "blocks": [
                {"t": "p", "h": r"Most reactions do not happen in one collision. They proceed through a sequence of <b>elementary steps</b>, each of which is a single molecular event. The set of steps is the <b>reaction mechanism</b>. The slowest step is the <b>rate-determining step</b>: it acts like the narrowest gate in a corridor, and the overall rate cannot be faster than the rate at which molecules pass through it."},
                {"t": "p", "h": r"A mechanism is plausible only if two things agree with experiment. First, the steps must add up to the overall balanced equation. Second, the rate law predicted from the slow step must match the observed rate law. If a fast equilibrium comes before the slow step, substitute the equilibrium expression to eliminate any intermediate from the final rate law."},
                {"t": "steps", "items": [
                    {"h": r"<b>Step 1 (fast, equilibrium):</b> $\ce{2NO <=> N2O2}$."},
                    {"h": r"<b>Step 2 (slow):</b> $\ce{N2O2 + O2 -> 2NO2}$."},
                    {"h": r"<b>Overall:</b> $\ce{2NO + O2 -> 2NO2}$."},
                    {"h": r"<b>Rate from the slow step:</b> $\text{rate} = k_2[\ce{N2O2}][\ce{O2}]$. Since $\ce{N2O2}$ is an intermediate, replace it using $K = [\ce{N2O2}]/[\ce{NO}]^2$, giving $\text{rate} = k[\ce{NO}]^2[\ce{O2}]$."},
                ]},
                {"t": "p", "h": r"A reaction that looks second order but behaves first order is called <b>pseudo-first-order</b>. The classic case is the acid-catalysed hydrolysis of an ester in water: $\ce{CH3COOCH3 + H2O -> CH3COOH + CH3OH}$. Water is the solvent and is present in huge excess, so its concentration barely changes. The rate law is really $\text{rate} = k'[\ce{ester}][\ce{H2O}]$, but $[\ce{H2O}]$ is effectively constant and is absorbed into a new constant, leaving $\text{rate} = k_{\text{obs}}[\ce{ester}]$."},
                {"t": "table", "head": ["Observation", "What it tells you"], "rows": [
                    ["Rate doubles when [A] doubles; [B] has no effect", "First order in A, zero order in B"],
                    ["Rate is unchanged when [A] changes", "Zero order in A; A may be a saturated catalyst surface"],
                    ["$t_{1/2}$ is constant as starting concentration changes", "First-order reaction"],
                    ["$t_{1/2}$ grows in proportion to initial concentration", "Zero-order reaction"],
                    [r"A plot of $1/[\ce{A}]$ against $t$ is linear", "Second-order reaction"],
                ], "cap": "Diagnostic tests for order. In an exam, use the test that matches the data given rather than trying to guess from the equation."},
                {"t": "ex", "title": "Writing a rate law from a mechanism", "q": r"For the mechanism above, show that the predicted rate law is $\text{rate} = k[\ce{NO}]^2[\ce{O2}]$, and state the molecularity of each step.", "steps": [
                    {"h": r"<b>Slow step governs:</b> $\text{rate} = k_2[\ce{N2O2}][\ce{O2}]$."},
                    {"h": r"<b>Fast equilibrium:</b> $K = \dfrac{[\ce{N2O2}]}{[\ce{NO}]^2}$, so $[\ce{N2O2}] = K[\ce{NO}]^2$."},
                    {"h": r"<b>Substitute:</b> $\text{rate} = k_2K[\ce{NO}]^2[\ce{O2}] = k[\ce{NO}]^2[\ce{O2}]$."},
                    {"h": r"<b>Molecularity:</b> step 1 is bimolecular (two $\ce{NO}$ molecules); step 2 is bimolecular (one $\ce{N2O2}$ and one $\ce{O2}$). Neither is termolecular."},
                ], "ans": r"$\text{rate} = k[\ce{NO}]^2[\ce{O2}]$; both elementary steps are bimolecular."},
                {"t": "key", "title": "What a mechanism must explain", "h": r"A good mechanism adds up to the overall equation, predicts the observed rate law, and uses only reasonable elementary steps. Molecularity greater than three is very rare because it would require four or more species to collide at the same instant with the right energy and orientation."},
                {"t": "recall", "q": "Why can a reaction with a large negative ΔG still be too slow to observe at room temperature?", "a": r"Thermodynamics says the reaction is favourable, but it says nothing about the height of the activation barrier. If $E_a$ is large, very few collisions at room temperature have enough energy to cross it, so the reaction is kinetically slow even though it is thermodynamically spontaneous. A catalyst or a higher temperature can supply a lower barrier or more energetic collisions."},
            ],
        },
    ],
    "recap": [
        {"term": "Rate", "text": r"Change in concentration per unit time, divided by the stoichiometric coefficient; units $\text{mol L}^{-1}\text{s}^{-1}$."},
        {"term": "Average vs instantaneous", "text": "Average rate is a chord over an interval; instantaneous rate is the tangent at one time."},
        {"term": "Rate law and order", "text": r"$\text{rate} = k[\ce{A}]^x[\ce{B}]^y$; order is $x+y$, found by experiment, not from the balanced equation."},
        {"term": "Molecularity", "text": "The number of species colliding in one elementary step; a positive whole number."},
        {"term": "Zero order", "text": r"$[\ce{R}] = [\ce{R}]_0 - kt$, $t_{1/2} = [\ce{R}]_0/2k$; a plot of [R] against $t$ is linear."},
        {"term": "First order", "text": r"$\ln[\ce{R}] = \ln[\ce{R}]_0 - kt$, $t_{1/2} = 0.693/k$; half-life is independent of concentration."},
        {"term": "Arrhenius", "text": r"$k = Ae^{-E_a/RT}$; a plot of $\ln k$ against $1/T$ has slope $-E_a/R$."},
        {"term": "Catalyst", "text": r"Lowers $E_a$ by providing an alternative pathway; does not change $\Delta H$ or the equilibrium constant."},
        {"term": "Rate-determining step", "text": "The slowest elementary step; it controls the overall rate and should predict the observed rate law."},
    ],
    "bank": {
        "mcq": [
            {"q": r"For $\ce{2A + B -> products}$, the rate law is $\text{rate} = k[\ce{A}]^2[\ce{B}]$. If [A] is doubled and [B] is halved, the rate becomes", "opts": ["2 times the original rate", "4 times the original rate", "half the original rate", "unchanged"], "ans": 0, "why": r"Rate $\propto [\ce{A}]^2[\ce{B}]$. Doubling A multiplies the rate by $2^2 = 4$; halving B multiplies it by $1/2$. The net factor is $4 \times 1/2 = 2$."},
            {"q": "The unit of the rate constant for a zero-order reaction is", "opts": [r"$\text{s}^{-1}$", r"$\text{mol}^{-1}\text{L s}^{-1}$", r"$\text{mol L}^{-1}\text{s}^{-1}$", r"$\text{mol}^{-2}\text{L}^2\text{s}^{-1}$"], "ans": 2, "why": r"For zero order, $\text{rate} = k$, so $k$ has the same unit as rate: $\text{mol L}^{-1}\text{s}^{-1}$."},
            {"q": "A first-order reaction has a half-life of 10 minutes. The percentage of reaction completed in 30 minutes is", "opts": ["50%", "75%", "87.5%", "99.9%"], "ans": 2, "why": r"Thirty minutes is three half-lives. The fraction left is $(1/2)^3 = 1/8 = 12.5\%$, so $87.5\%$ has reacted."},
            {"q": r"For a zero-order reaction, the half-life is 20 minutes when the initial concentration is $0.10\ \text{mol L}^{-1}$. If the initial concentration is doubled, the half-life becomes", "opts": ["10 minutes", "40 minutes", "20 minutes", "80 minutes"], "ans": 1, "why": r"For zero order, $t_{1/2} = [\ce{R}]_0/2k$, so the half-life is directly proportional to the initial concentration. Doubling the concentration doubles the half-life to 40 minutes."},
            {"q": r"For a reaction obeying the Arrhenius equation, a plot of $\ln k$ against $1/T$ gives a straight line whose slope is", "opts": [r"$E_a/R$", r"$-E_a$", r"$-E_a/R$", r"$A/R$"], "ans": 2, "why": r"From $\ln k = \ln A - E_a/RT$, the slope is $-E_a/R$ and the intercept is $\ln A$."},
        ],
        "ar": [
            {"assertion": "The rate of a reaction usually decreases as the reaction proceeds.", "reason": "The order of a reaction is always equal to the stoichiometric coefficients in the balanced equation.", "ans": 2, "why": r"The assertion is true: reactants are consumed, so collisions become less frequent. The reason is false: orders are experimental and need not match the coefficients."},
            {"assertion": "A catalyst does not change the equilibrium constant of a reversible reaction.", "reason": "A catalyst lowers the activation energy of both the forward and the reverse reactions by the same amount.", "ans": 0, "why": r"Both statements are true, and the second explains the first. Equal lowering of the two barriers leaves the difference in energy between reactants and products — and therefore $K$ — unchanged."},
        ],
        "vsa": [
            {"q": "Define the order of a reaction.", "a": "The order of a reaction is the sum of the powers to which the reactant concentrations are raised in the experimentally determined rate law."},
            {"q": "What is meant by an elementary reaction?", "a": "An elementary reaction is one that takes place in a single step, exactly as written; its stoichiometry can be used to write its rate law."},
            {"q": r"A first-order reaction has a half-life of $6.93\ \text{min}$. Calculate its rate constant.", "a": r"$k = 0.693/t_{1/2} = 0.693/6.93\ \text{min} = 0.100\ \text{min}^{-1}$."},
        ],
        "sa": [
            {"q": "Give three differences between the order of a reaction and its molecularity.", "a": r"(i) Order is the sum of the powers in the experimental rate law; molecularity is the number of species colliding in an elementary step. (ii) Order can be zero or fractional; molecularity is always a positive whole number. (iii) Order applies to both elementary and complex reactions; molecularity applies only to elementary reactions."},
            {"q": r"Derive the half-life of a zero-order reaction and explain how it depends on the initial concentration.", "a": r"For zero order, $[\ce{R}] = [\ce{R}]_0 - kt$. At $t = t_{1/2}$, $[\ce{R}] = [\ce{R}]_0/2$, so $[\ce{R}]_0/2 = [\ce{R}]_0 - kt_{1/2}$ and $t_{1/2} = [\ce{R}]_0/2k$. The half-life is directly proportional to the initial concentration and inversely proportional to $k$."},
            {"q": r"The rate constant of a reaction is $6.0 \times 10^{-3}\ \text{s}^{-1}$ at $50^\circ\text{C}$ and $9.0 \times 10^{-3}\ \text{s}^{-1}$ at $100^\circ\text{C}$. Estimate $E_a$ using the two-temperature Arrhenius equation. ($R = 8.314\ \text{J K}^{-1}\text{mol}^{-1}$)", "a": r"$T_1 = 323\ \text{K}$, $T_2 = 373\ \text{K}$, $k_2/k_1 = 1.5$. $\log(1.5) = \dfrac{E_a}{2.303R}\dfrac{50}{323 \times 373}$. Solving gives $E_a \approx 8.1\ \text{kJ mol}^{-1}$."},
        ],
        "la": [
            {"q": r"(a) Starting from the differential rate law, derive the integrated rate law and half-life for a first-order reaction. (b) A first-order reaction is 50% complete in $77.8\ \text{min}$. Calculate the time needed for 30% completion.", "a": r"(a) $-\dfrac{d[\ce{R}]}{dt} = k[\ce{R}]$; integrating gives $\ln[\ce{R}] = \ln[\ce{R}]_0 - kt$, or $k = \dfrac{2.303}{t}\log\dfrac{[\ce{R}]_0}{[\ce{R}]}$. At $t_{1/2}$, $[\ce{R}] = [\ce{R}]_0/2$, so $t_{1/2} = 0.693/k$. (b) $k = 0.693/77.8 = 8.91 \times 10^{-3}\ \text{min}^{-1}$. For 30% completion, $t = \dfrac{2.303}{8.91 \times 10^{-3}}\log\dfrac{100}{70} \approx 40\ \text{min}$."},
            {"q": r"(a) Explain, using collision theory, why the rate of a reaction increases with temperature and why a catalyst increases the rate. (b) The rate constant doubles when the temperature changes from $298\ \text{K}$ to $308\ \text{K}$. Calculate $E_a$.", "a": r"(a) At higher temperature molecules move faster, collide more often, and — much more importantly — a larger fraction has energy at least equal to $E_a$, so more collisions cross the barrier. A catalyst provides an alternative pathway of lower $E_a$, increasing the fraction of successful collisions without changing $\Delta H$. (b) Using $\log(k_2/k_1) = \dfrac{E_a}{2.303R}\dfrac{T_2-T_1}{T_1T_2}$ with $k_2/k_1 = 2$ gives $E_a \approx 52.9\ \text{kJ mol}^{-1}$."},
        ],
        "cb": [{
            "title": "The iodine clock and the order of a reaction",
            "intro": r"A group studies the reaction between persulphate ions and iodide ions: $\ce{S2O8^{2-} + 2I- -> 2SO4^{2-} + I2}$. They mix measured volumes of potassium persulphate and potassium iodide solutions and time how long the mixture takes to turn blue in the presence of starch. Doubling the persulphate concentration halves the time; doubling the iodide concentration also halves the time.",
            "parts": [
                {"q": "What is the order of the reaction with respect to each reactant, and what is the overall order?", "a": r"Doubling either reactant doubles the rate (halves the time for the same amount of reaction), so the reaction is first order in $\ce{S2O8^{2-}}$ and first order in $\ce{I-}$. The overall order is 2.", "m": 2},
                {"q": "Write the rate law and give the units of the rate constant.", "a": r"$\text{rate} = k[\ce{S2O8^{2-}}][\ce{I-}]$. For an overall second-order reaction, $k$ has units $\text{mol}^{-1}\text{L s}^{-1}$.", "m": 2},
                {"q": "Why is starch added only in a small amount rather than as the main reagent?", "a": r"Starch is an indicator, not a reactant. It turns blue only when free iodine appears, which marks the end point. Adding a large amount would not change the rate and could obscure the colour change.", "m": 1},
            ],
        }],
    },
}


from content.chapters.deep.c03 import EXTRA as _AUTO_EXTRA

CHAPTER["sections"].extend(_AUTO_EXTRA)
