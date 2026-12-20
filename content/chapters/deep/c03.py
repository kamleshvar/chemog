"""Deep NCERT-style study notes for Chapter 3 — Chemical Kinetics."""

from content.blocks import P, LEAD, L, K, TIP, WARN, F, TB, ST, EX, CK, RC  # noqa: F401


EXTRA = [
    {
        "id": "measuring-rates-experimentally",
        "kicker": "3.6",
        "title": "Measuring rates and the factors that change them",
        "blocks": [
            LEAD(r"Thermodynamics tells whether a reaction is feasible; <b>chemical kinetics</b> tells how fast it proceeds. The <b>rate of reaction</b> is the change in concentration of a reactant or product per unit time. For a general reaction $\ce{aA + bB -> cC + dD}$, the rate is defined by dividing the rate of change of each species by its stoichiometric coefficient, so that one reaction has one rate."),
            F(r"\text{Rate}=-\frac{1}{a}\frac{d[\ce{A}]}{dt}=-\frac{1}{b}\frac{d[\ce{B}]}{dt}=+\frac{1}{c}\frac{d[\ce{C}]}{dt}=+\frac{1}{d}\frac{d[\ce{D}]}{dt}", r"Units: mol L$^{-1}$ s$^{-1}$ (or atm s$^{-1}$ for gaseous reactions measured by pressure). $[\ ]$ denotes concentration in mol L$^{-1}$; $t$ is in seconds."),
            TB(["Quantity", "Meaning", "How obtained from a concentration–time graph"], [
                ["Average rate", "Rate over a finite interval $\\Delta t$", "Slope of the chord joining two points on the [R]–time curve; take the negative and divide by the stoichiometric coefficient"],
                ["Instantaneous rate", "Rate at one particular instant", "Slope of the tangent to the curve at that time"],
                ["Initial rate", "Instantaneous rate at $t=0$", "Slope of the tangent at the start; most convenient for finding rate laws"],
            ]),
            P(r"<b>Experimental methods of following a reaction.</b> To measure a rate we must monitor concentration (or a property proportional to it) as a function of time. <b>Chemical methods</b> withdraw samples at intervals and arrest the reaction (by cooling, diluting or removing a catalyst) before titrating or analysing them. <b>Physical methods</b> measure a property continuously and are faster: pressure of a gas at constant volume (e.g. $\ce{2N2O5 -> 4NO2 + O2}$), colour intensity with a spectrophotometer (iodine clock, $\ce{KMnO4}$ decolourisation), optical rotation (inversion of cane sugar), electrical conductance (hydrolysis of esters, precipitation titrations), pH changes, and volume changes of a gas collected over water."),
            P(r"<b>Factors affecting the rate of reaction.</b>"),
            L([
                "<b>Nature of reactants:</b> ionic reactions in solution (e.g. $\\ce{AgNO3 + NaCl}$) are fast because no covalent bonds need breaking; covalent reactions (hydrolysis, esterification) are slow. Finely divided solids react faster than lumps because more surface atoms are exposed.",
                "<b>Surface area of a solid:</b> a powder reacts much faster than a lump — dust explosions in flour mills and coal mines are dramatic examples.",
                "<b>Concentration of reactants:</b> more frequent collisions per unit volume increase the rate; the dependence is quantified by the rate law.",
                "<b>Temperature:</b> for most reactions near room temperature, a rise of about 10 K roughly doubles the rate, because the fraction of molecules with energy above $E_a$ increases sharply (described by the Arrhenius equation).",
                "<b>Catalyst:</b> a catalyst provides an alternative path of lower activation energy; it increases the rate without being consumed and without changing the thermodynamics ($\\Delta H$, $K_{eq}$).",
                "<b>Light:</b> photochemical reactions occur only in the presence of light of suitable frequency (photosynthesis, formation of ozone in the stratosphere, photography).",
                "<b>Physical state and pressure:</b> reactions between gases are faster at higher pressure because concentration increases; reactions in solution depend on the solvent (polar solvents speed ionic reactions).",
            ]),
            EX(r"Relating rates of different species", r"In the reaction $\ce{2N2O5 -> 4NO2 + O2}$, the rate of disappearance of $\ce{N2O5}$ at a certain time is $2.5\times 10^{-4}\ \text{mol L}^{-1}\text{s}^{-1}$. Find the rate of reaction, the rate of appearance of $\ce{NO2}$ and the rate of formation of $\ce{O2}$.", [
                r"Rate $=-\frac{1}{2}\frac{\Delta[\ce{N2O5}]}{\Delta t}=\frac{1}{2}(2.5\times 10^{-4})=1.25\times 10^{-4}\ \text{mol L}^{-1}\text{s}^{-1}$.",
                r"$\frac{\Delta[\ce{NO2}]}{\Delta t}=4\times\text{rate}=5.0\times 10^{-4}\ \text{mol L}^{-1}\text{s}^{-1}$.",
                r"$\frac{\Delta[\ce{O2}]}{\Delta t}=1\times\text{rate}=1.25\times 10^{-4}\ \text{mol L}^{-1}\text{s}^{-1}$.",
            ], r"Rate of reaction $=1.25\times 10^{-4}\ \text{mol L}^{-1}\text{s}^{-1}$; $\ce{NO2}$ appears at $5.0\times 10^{-4}$ and $\ce{O2}$ at $1.25\times 10^{-4}\ \text{mol L}^{-1}\text{s}^{-1}$."),
            CK(r"For $\ce{H2 + I2 -> 2HI}$, the rate of formation of HI is $4.0\times 10^{-4}\ \text{mol L}^{-1}\text{s}^{-1}$. What is the rate of the reaction?", [r"$4.0\times 10^{-4}$", r"$8.0\times 10^{-4}$", r"$2.0\times 10^{-4}$", r"$1.0\times 10^{-4}$ in mol L$^{-1}$s$^{-1}$"], 2, r"Rate $=\frac{1}{2}\,\Delta[\ce{HI}]/\Delta t = \frac{1}{2}(4.0\times 10^{-4})=2.0\times 10^{-4}\ \text{mol L}^{-1}\text{s}^{-1}$."),
        ],
    },
    {
        "id": "integrated-rate-laws-deep",
        "kicker": "3.7",
        "title": "Integrated rate equations: zero and first order in full",
        "blocks": [
            LEAD(r"The <b>rate law</b> is an experimentally determined expression relating the reaction rate to the concentrations of reactants (and sometimes products), with a proportionality constant $k$, the <b>rate constant</b> or specific reaction rate. The <b>order</b> with respect to a reactant is the power to which its concentration is raised in the experimental rate law; the overall order is the sum of these powers. <b>Molecularity</b> is the number of species that actually collide in an elementary step and is always a whole number; order can be zero, fractional or negative."),
            P(r"A <b>zero-order reaction</b> proceeds at a rate independent of reactant concentration. This happens when the rate-determining step does not involve the reactant — for example, the decomposition of $\ce{NH3}$ on a hot platinum surface (when Pt is saturated) or certain photochemical reactions. For $\ce{A -> products}$, rate $=k[\ce{A}]^0=k$:"),
            F(r"[\ce{A}]_t=[\ce{A}]_0-kt,\qquad k=\frac{[\ce{A}]_0-[\ce{A}]_t}{t},\qquad t_{1/2}=\frac{[\ce{A}]_0}{2k}", r"Zero order: a plot of [A] against $t$ is a straight line with slope $-k$; the half-life is directly proportional to the initial concentration. Units of $k$: mol L$^{-1}$ s$^{-1}$."),
            P(r"A <b>first-order reaction</b> has rate $=k[\ce{A}]$. Separating variables and integrating from $t=0$ to $t$ gives the integrated rate equation below. It is the rate law of radioactive decay, of many isomerisations, and of the hydrolysis of esters in acidic medium when water is in large excess."),
            F(r"\ln\frac{[\ce{A}]_0}{[\ce{A}]_t}=kt\quad\Rightarrow\quad k=\frac{1}{t}\ln\frac{[\ce{A}]_0}{[\ce{A}]_t}=\frac{2.303}{t}\log\frac{[\ce{A}]_0}{[\ce{A}]_t}", r"First order: a plot of $\ln[\ce{A}]$ against $t$ is a straight line with slope $-k$ and intercept $\ln[\ce{A}]_0$; a plot of $\log([\ce{A}]_0/[\ce{A}])$ against $t$ is linear with slope $k/2.303$. Units of $k$: s$^{-1}$ (time$^{-1}$), independent of concentration."),
            F(r"[\ce{A}]_t=[\ce{A}]_0e^{-kt},\qquad t_{1/2}=\frac{0.693}{k}", r"The half-life of a first-order reaction is independent of the initial concentration. After $n$ half-lives, the fraction remaining is $(1/2)^n$ and the fraction reacted is $1-(1/2)^n$."),
            TB(["Feature", "Zero order", "First order"], [
                ["Rate law", r"Rate $=k$", r"Rate $=k[\ce{A}]$"],
                ["Integrated form", r"$[\ce{A}]_t=[\ce{A}]_0-kt$", r"$\ln([\ce{A}]_0/[\ce{A}]_t)=kt$"],
                ["Linear plot", r"$[\ce{A}]$ vs $t$ (slope $-k$)", r"$\ln[\ce{A}]$ vs $t$ (slope $-k$)"],
                ["Units of $k$", "mol L$^{-1}$ s$^{-1}$", "s$^{-1}$"],
                ["Half-life", r"$t_{1/2}=[\ce{A}]_0/(2k)$; depends on $[\ce{A}]_0$", r"$t_{1/2}=0.693/k$; independent of $[\ce{A}]_0$"],
                ["Fraction reacted in time $t$", r"$x=k t/[\ce{A}]_0$", r"$x/[\ce{A}]_0=1-e^{-kt}$"],
            ], r"Telling zero and first order apart: only first order has a concentration-independent half-life and a constant $k$ from $\ln([\ce{A}]_0/[\ce{A}]_t)/t$."),
            EX(r"First-order half-life and remaining amount", r"A first-order reaction is 75% complete in 60 minutes. Find (a) the half-life and (b) the time required for 99% completion. ($\log 2=0.3010$, $\log 100=2$)", [
                r"75% reacted means 25% remains: $[\ce{A}]_t/[\ce{A}]_0=1/4=(1/2)^2$, so two half-lives have passed: $t_{1/2}=60/2=30\ \text{min}$.",
                r"$k=0.693/t_{1/2}=0.693/30=0.0231\ \text{min}^{-1}$.",
                r"For 99% completion, 1% remains: $t=\dfrac{2.303}{k}\log\dfrac{100}{1}=\dfrac{2.303}{0.0231}\times 2=199.4\ \text{min}$.",
            ], r"(a) $t_{1/2}=30\ \text{min}$; (b) $t_{99\%}\approx 199\ \text{min}$ (about 6.6 half-lives)."),
            EX(r"Using the integrated first-order equation", r"The rate constant for a first-order reaction is $5.0\times 10^{-3}\ \text{s}^{-1}$. What fraction of the reactant remains after 200 s? ($\log 2=0.3010$)", [
                r"$kt=5.0\times 10^{-3}\times 200=1.00$.",
                r"$\log([\ce{A}]_0/[\ce{A}]_t)=kt/2.303=1.00/2.303=0.434$.",
                r"$[\ce{A}]_0/[\ce{A}]_t=10^{0.434}=2.72$, so $[\ce{A}]_t/[\ce{A}]_0=1/2.72=0.368$ (about 36.8% remains).",
            ], r"About 0.368 (36.8%) remains, since $e^{-kt}=e^{-1}=0.368$. One half-life here is $0.693/(5.0\times 10^{-3})=138.6\ \text{s}$."),
            WARN(r"The integrated equation for a first-order reaction uses the ratio of initial to final concentration of the <b>same</b> substance. To find the fraction reacted, subtract the remaining fraction from 1. In numerical problems, take logarithms consistently (base 10 with 2.303 or natural log with $e$)."),
            CK("For a first-order reaction, what percentage of the reactant reacts in three half-lives?", ["25%", "50%", "75%", "87.5%"], 3, r"After three half-lives the fraction remaining is $(1/2)^3=1/8=12.5\%$, so $100-12.5=87.5\%$ has reacted."),
        ],
    },
    {
        "id": "arrhenius-collision-theory",
        "kicker": "3.8",
        "title": "Temperature, the Arrhenius equation and collision theory",
        "blocks": [
            LEAD(r"The rate of almost every reaction increases dramatically with temperature — a rise of 10 K often doubles or triples the rate. The reason is not that molecules collide more often (collision frequency rises only slightly, roughly as $\sqrt{T}$), but that a much larger fraction of collisions has enough energy to overcome the activation-energy barrier."),
            P(r"The <b>Arrhenius equation</b> expresses the temperature dependence of the rate constant:"),
            F(r"k=A\,e^{-E_a/RT},\qquad \ln k=\ln A-\frac{E_a}{RT},\qquad \log k=\log A-\frac{E_a}{2.303RT}", r"$A$ is the pre-exponential (frequency) factor, related to collision frequency and orientation; $E_a$ is the activation energy (J mol$^{-1}$); $R=8.314\ \text{J K}^{-1}\text{mol}^{-1}$. A plot of $\ln k$ versus $1/T$ is a straight line of slope $-E_a/R$ and intercept $\ln A$."),
            F(r"\ln\frac{k_2}{k_1}=\frac{E_a}{R}\left(\frac{1}{T_1}-\frac{1}{T_2}\right),\qquad \log\frac{k_2}{k_1}=\frac{E_a}{2.303R}\left(\frac{1}{T_1}-\frac{1}{T_2}\right)", r"Two-point form: if $k_1$ at $T_1$ and $k_2$ at $T_2$ are known, $E_a$ follows. An increase of $T$ makes $1/T$ smaller, so $k$ increases."),
            EX(r"Activation energy from two rate constants", r"The rate constant of a reaction doubles when its temperature rises from 300 K to 310 K. Calculate the activation energy. ($R=8.314\ \text{J K}^{-1}\text{mol}^{-1}$)", [
                r"$\ln(k_2/k_1)=\ln 2=0.693$; $T_1=300\ \text{K}$, $T_2=310\ \text{K}$.",
                r"$\dfrac{1}{T_1}-\dfrac{1}{T_2}=\dfrac{310-300}{300\times 310}=\dfrac{10}{93000}=1.075\times 10^{-4}\ \text{K}^{-1}$.",
                r"$E_a=\dfrac{R\ln(k_2/k_1)}{1/T_1-1/T_2}=\dfrac{8.314\times 0.693}{1.075\times 10^{-4}}=5.36\times 10^4\ \text{J mol}^{-1}$.",
            ], r"$E_a\approx 53.6\ \text{kJ mol}^{-1}$. This is a typical value; a catalyst lowers it, a rough rule is that $E_a$ must be about 50 kJ mol$^{-1}$ for doubling to occur over 10 K near room temperature."),
            P(r"<b>Collision theory.</b> Molecules react only when they collide, but most collisions do not lead to reaction. Two conditions must be met: (i) the molecules must collide with enough kinetic energy to overcome the activation-energy barrier and break the relevant bonds; (ii) they must collide with the proper <b>orientation</b> so the reactive parts meet. The rate is therefore proportional to the rate of <b>effective collisions</b>:"),
            F(r"\text{Rate}=Z_{AB}\,e^{-E_a/RT}\times P \quad\Rightarrow\quad k=P\,Z_{AB}\,e^{-E_a/RT}=A\,e^{-E_a/RT}", r"$Z_{AB}$ is the collision frequency per unit volume, $e^{-E_a/RT}$ is the fraction of collisions with energy $\ge E_a$ (from the Maxwell–Boltzmann distribution), and $P$ is the steric (probability) factor accounting for orientation; $A=PZ_{AB}$."),
            L([
                "<b>Maxwell–Boltzmann distribution:</b> at any temperature molecular kinetic energies are spread over a wide range. The area under the curve to the right of $E_a$ gives the fraction of molecules able to react. Raising the temperature flattens and broadens the curve (the total area stays constant), shifting it to higher energies and increasing the area beyond $E_a$ sharply — hence the exponential rise in rate.",
                "<b>Activation energy ($E_a$):</b> the minimum extra energy that colliding molecules must have so that old bonds break and the activated complex (transition state) forms. A reaction with a large $E_a$ is slow at ordinary temperature; one with a small $E_a$ is fast. $E_a$ is independent of temperature (approximately) and of concentration.",
                "<b>Threshold energy:</b> the minimum total energy molecules must possess for a fruitful collision = average energy of molecules at that temperature + activation energy. The difference between threshold energy and average energy is $E_a$.",
                "<b>Catalyst:</b> provides an alternative reaction pathway with a <b>lower $E_a$</b>. More collisions then have sufficient energy, so $k$ increases and the reaction speeds up. The catalyst is not consumed; it does not change $\\Delta H$ or the equilibrium constant or the position of equilibrium — it only helps equilibrium to be reached sooner. It may be <b>homogeneous</b> (same phase, e.g. $\\ce{H+}$ catalysing ester hydrolysis), <b>heterogeneous</b> (different phase, e.g. Fe in the Haber process, Pt in the contact process or in catalytic converters, Ni in hydrogenation), or an <b>enzyme</b> (highly specific biological catalyst).",
                "<b>Promoters and poisons:</b> a promoter increases a catalyst's efficiency (molybdenum promotes iron in the Haber process); a poison or inhibitor destroys or blocks the catalyst's activity (sulphur compounds poison platinum catalysts; arsenic poisons the contact-process catalyst).",
                "<b>Autocatalysis:</b> a product itself catalyses the reaction, so the rate starts slow and then increases — e.g. oxidation of oxalic acid by permanganate, where $\\ce{Mn^2+}$ formed catalyses the reaction.",
            ]),
            TB(["Process", "Catalyst", "Typical conditions / notes"], [
                ["Ammonia synthesis (Haber)", "Iron with Mo promoter", "450–500 °C, 200 atm, N$_2$:H$_2$ = 1:3"],
                ["Sulphuric acid (contact process)", r"$\ce{V2O5}$", r"$\ce{SO2 + O2 <=> SO3}$, 700–720 K, 2 atm"],
                ["Hydrogenation of oils", "Nickel", "Fine Ni, H$_2$, heat; converts unsaturated oils to vanaspati"],
                ["Oxidation of ammonia (Ostwald process)", "Platinum gauge", "800 °C; $\\ce{4NH3 + 5O2 -> 4NO + 6H2O}$"],
                ["Catalytic converter in cars", "Pt, Pd, Rh on ceramic", "Converts CO, unburnt hydrocarbons to CO$_2$, H$_2$O; NO$_x$ to N$_2$; uses unleaded petrol to avoid Pb poisoning"],
                ["Digestion of food", "Enzymes (amylase, pepsin, trypsin)", "Body temperature, near-neutral or specific pH"],
            ], r"Every industrial catalyst trades selectivity and cost against rate. Enzymes are far more selective and work under mild conditions."),
            CK("Adding a catalyst to a reversible reaction at equilibrium does which of the following?", ["Increases the equilibrium constant", "Makes the reaction more exothermic", "Lowers the activation energy in both directions equally", "Shifts the equilibrium to the right"], 2, r"A catalyst offers a lower-energy path for both the forward and reverse reactions, so equilibrium is reached faster but the position of equilibrium and $K$ stay unchanged. It does not alter the enthalpy change of the reaction."),
            RC("Why does a 10 K rise in temperature roughly double the rate even though the collision frequency increases only slightly?", r"The collision frequency is roughly proportional to $\sqrt{T}$, a change of only about 1.6% for a 10 K rise. The rate increase comes from the exponential factor $e^{-E_a/RT}$: at higher $T$, a much larger fraction of the Maxwell–Boltzmann distribution lies above $E_a$, so the fraction of effective collisions rises sharply."),
        ],
    },
    {
        "id": "mechanisms-and-pseudo-order",
        "kicker": "3.9",
        "title": "Reaction mechanisms, the slow step and pseudo-first-order reactions",
        "blocks": [
            LEAD(r"A balanced equation shows the overall change but says nothing about the route. A <b>reaction mechanism</b> is the sequence of elementary steps by which reactants become products. An <b>elementary step</b> is a single collision or event; its <b>molecularity</b> is the number of species that come together in it (1 for unimolecular, 2 for bimolecular, rarely 3). Molecularity of an elementary step equals its order; for the overall reaction, order is experimental and may differ from molecularity."),
            P(r"The <b>rate-determining step</b> is the slowest step of the mechanism, and it controls the overall rate. Its rate law (with any fast pre-equilibrium applied) determines the observed rate law. Consequences: the observed order may differ from the stoichiometric coefficients; fractional orders arise when a species takes part in a fast equilibrium that precedes the slow step; a large excess of a reactant can make the reaction appear first order even when two species are involved."),
            TB(["Overall reaction", "Mechanism (elementary steps)", "Rate law"], [
                [r"$\ce{2NO + O2 -> 2NO2}$", r"1. $\ce{NO + NO <=> N2O2}$ (fast)  2. $\ce{N2O2 + O2 -> 2NO2}$ (slow)", r"Rate $=k[\ce{NO}]^2[\ce{O2}]$; overall order 3"],
                [r"$\ce{H2 + I2 -> 2HI}$", r"1. $\ce{I2 <=> 2I}$ (fast)  2. $\ce{2I + H2 -> 2HI}$ (slow)", r"Rate $=k[\ce{H2}][\ce{I2}]$; overall order 2"],
                [r"$\ce{2H2O2 ->[I-] 2H2O + O2}$", r"1. $\ce{H2O2 + I- -> H2O + IO-}$ (slow)  2. $\ce{H2O2 + IO- -> H2O + O2 + I-}$ (fast)", r"Rate $=k[\ce{H2O2}][\ce{I-}]$; Pt or I$^-$ catalyst, not used up"],
                [r"$\ce{CH3COOCH3 + H2O ->[H+] CH3COOH + CH3OH}$", "Single slow bimolecular step between ester and water (in acidic medium); large excess of water", r"Rate $=k[\ce{CH3COOCH3}][\ce{H2O}]$, but water is in such excess that it is nearly constant: $k'=k[\ce{H2O}]$, so rate $=k'[\text{ester}]$"],
                [r"$\ce{C12H22O11 + H2O ->[H+] C6H12O6 + C6H12O6}$ (sucrose)", r"Hydrolysis in water with a large excess of water and $\ce{H+}$ catalyst", r"Rate $=k[\text{sucrose}]$; pseudo-first-order"],
            ], r"Mechanisms are hypotheses; a proposed mechanism is accepted only if each step is plausible and the derived rate law matches experiment."),
            P(r"<b>Pseudo-first-order reactions.</b> A reaction that is truly second order (bimolecular) can behave as first order when one reactant is present in very large excess. Its concentration remains almost constant during the reaction, so it is absorbed into the rate constant: rate $=k'[\ce{A}]$ where $k'=k[\ce{B}]_0$. The hydrolysis of cane sugar (inversion) is followed by measuring the change in optical rotation; the reaction is first order in sucrose and pseudo first order overall. The hydrolysis of an ester in acid and many biological hydrolyses are similar."),
            EX(r"Finding a rate law from a mechanism", r"For $\ce{2NO + O2 -> 2NO2}$, a proposed mechanism is: (i) $\ce{NO + NO <=> N2O2}$ fast, with equilibrium constant $K$; (ii) $\ce{N2O2 + O2 -> 2NO2}$ slow with rate constant $k_2$. Derive the rate law.", [
                r"The slow step controls the rate: rate $=k_2[\ce{N2O2}][\ce{O2}]$.",
                r"From the fast equilibrium: $K=[\ce{N2O2}]/[\ce{NO}]^2$, so $[\ce{N2O2}]=K[\ce{NO}]^2$.",
                r"Substitute: rate $=k_2K[\ce{NO}]^2[\ce{O2}]=k[\ce{NO}]^2[\ce{O2}]$.",
            ], r"Rate $=k[\ce{NO}]^2[\ce{O2}]$, a third-order reaction (second order in NO, first in $\ce{O2}$), consistent with experiment. The intermediate $\ce{N2O2}$ does not appear in the overall equation."),
            EX(r"Pseudo-first-order rate constant", r"Hydrolysis of an ester in water has an observed (pseudo-first-order) rate constant of $2.0\times 10^{-3}\ \text{min}^{-1}$. If the true second-order rate constant is $3.6\times 10^{-5}\ \text{L mol}^{-1}\text{min}^{-1}$, what is the concentration of water in the medium (assumed constant)?", [
                r"Rate $=k[\text{ester}][\ce{H2O}]=k_{\text{obs}}[\text{ester}]$, so $k_{\text{obs}}=k[\ce{H2O}]$.",
                r"$[\ce{H2O}] = k_{\text{obs}}/k = 2.0\times 10^{-3}/3.6\times 10^{-5}=55.6\ \text{mol L}^{-1}$.",
                r"This is essentially the concentration of pure water ($1000/18=55.5\ \text{M}$), confirming that the large excess of water makes its concentration effectively constant.",
            ], r"$[\ce{H2O}]\approx 55.6\ \text{M}$. A constant concentration of an excess reactant is folded into $k_{\text{obs}}$, which is why a bimolecular hydrolysis behaves as first order."),
            P(r"<b>Methods of determining order.</b> (i) <b>Initial-rate method:</b> measure initial rate for different starting concentrations and see how rate changes; doubling [A] doubles rate → first order in A, quadruples → second order. (ii) <b>Integrated-rate method:</b> try the zero-, first- and second-order integrated equations and see which gives a constant $k$ (or a straight-line plot). (iii) <b>Half-life method:</b> if $t_{1/2}$ is independent of initial concentration, order is one; if $t_{1/2}\propto 1/[\ce{A}]_0$, order is two; if $t_{1/2}\propto[\ce{A}]_0$, order is zero. (iv) <b>Differential method (van't Hoff):</b> plot rate against concentration on a log–log scale; the slope is the order."),
            TB(["Aspect", "Order", "Molecularity"], [
                ["Definition", "Sum of powers in the experimental rate law", "Number of species colliding in an elementary step"],
                ["Determined by", "Experiment", "Balanced chemical equation of the elementary step"],
                ["Possible values", "Zero, positive, negative, fractional", "1, 2, 3 (positive whole numbers)"],
                ["Applies to", "Overall reaction", "Elementary reaction only"],
                ["Can be >3?", "Rarely, but possible", "No — three is the practical upper limit"],
            ], r"Order and molecularity are equal only for a simple elementary reaction. For a complex reaction they can differ."),
            CK(r"For the reaction $\ce{A + B -> products}$, doubling [A] increases the rate by a factor of 2, while doubling [B] increases it by a factor of 4. What is the rate law?", [r"$k[\ce{A}][\ce{B}]$", r"$k[\ce{A}][\ce{B}]^2$", r"$k[\ce{A}]^2[\ce{B}]$", r"$k[\ce{A}][\ce{B}]^4$"], 1, r"Rate is first order in A (doubling A doubles rate) and second order in B (doubling B quadruples rate), so rate $=k[\ce{A}][\ce{B}]^2$, overall order 3."),
            RC("Why can a termolecular elementary step be rare?", r"Three molecules must collide simultaneously in the right orientation and with sufficient energy. The probability of a three-body collision is extremely small, so most third-order reactions proceed through two bimolecular steps, with the slower step controlling the rate."),
        ],
    },
]
