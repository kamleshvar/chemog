CHAPTER = {
    "slug": "aldehydes-ketones-and-carboxylic-acids",
    "number": 8,
    "unit_label": "Unit VIII",
    "title": "Aldehydes, Ketones and Carboxylic Acids",
    "marks": 8,
    "minutes": 20,
    "accent": "#c2255c",
    "tagline": "The sweet smell of vanilla is an aldehyde, the sharp bite of vinegar is an acid, and a silver mirror is all that separates one from the other.",
    "emblem": r'''
<svg viewBox="0 0 240 240" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="A carbonyl group with a carbon–oxygen double bond beside a benzene ring">
  <circle cx="120" cy="122" r="104" fill="rgba(255,255,255,0.10)" stroke="rgba(255,255,255,0.55)" stroke-width="2" stroke-dasharray="4 8"/>
  <line x1="118" y1="112" x2="146" y2="92" stroke="#e6ff4d" stroke-width="6" stroke-linecap="round"/>
  <line x1="126" y1="122" x2="154" y2="102" stroke="#e6ff4d" stroke-width="6" stroke-linecap="round"/>
  <circle cx="170" cy="74" r="28" fill="#e6ff4d"/>
  <text x="170" y="86" text-anchor="middle" font-family="Instrument Sans, sans-serif" font-size="36" font-weight="700" fill="#0f1b2d">O</text>
  <text x="96" y="152" text-anchor="middle" font-family="Instrument Sans, sans-serif" font-size="70" font-weight="700" fill="#fff">C</text>
  <line x1="80" y1="160" x2="60" y2="176" stroke="#fff" stroke-width="6" stroke-linecap="round"/>
  <text x="48" y="198" text-anchor="middle" font-family="Instrument Sans, sans-serif" font-size="38" font-weight="700" fill="#fff">H</text>
  <line x1="118" y1="158" x2="140" y2="174" stroke="#fff" stroke-width="6" stroke-linecap="round"/>
  <g fill="rgba(255,255,255,0.14)" stroke="#fff" stroke-width="5" stroke-linejoin="round">
    <path d="M174 152 L200 167 L200 197 L174 212 L148 197 L148 167 Z"/>
  </g>
  <circle cx="174" cy="182" r="11" fill="none" stroke="#e6ff4d" stroke-width="4"/>
  <path d="M50 42 l4 9 9 4 -9 4 -4 9 -4 -9 -9 -4 9 -4 z" fill="#e6ff4d"/>
  <path d="M196 36 l3 6 6 3 -6 3 -3 6 -3 -6 -6 -3 6 -3 z" fill="rgba(255,255,255,0.8)"/>
  <circle cx="38" cy="120" r="5" fill="rgba(255,255,255,0.7)"/>
</svg>''',
    "hook": [
        "Crush a few almonds and the air fills with a smell that is unmistakably bitter and sweet at once. That smell is benzaldehyde, a benzene ring carrying a carbonyl group. Nearby, in vinegar, sits acetic acid — the same sort of carbon, joined to a different set of atoms. One molecule is the classic target for a nucleophile; the other is the classic acid of the organic laboratory.",
        "Aldehydes and ketones do most of organic chemistry’s quiet work: they are the reactive hinges where a carbon chain is lengthened, a ring is closed, or a sugar is recognised. Carboxylic acids sit one oxidation step further along and give us soaps, preservatives and the sourness of every fruit. Once you can read a carbonyl group, half of organic synthesis stops looking like a list and starts looking like a plan.",
    ],
    "objectives": [
        "name aldehydes and ketones and describe the polarity and reactivity of the carbonyl group",
        "prepare aldehydes and ketones by oxidation, ozonolysis, hydration of alkynes, Rosenmund reduction and Friedel–Crafts acylation",
        "predict the products of nucleophilic addition of HCN, NaHSO3, alcohols, ammonia derivatives and Grignard reagents, and of reducing agents",
        "distinguish aldehydes, ketones and alcohols using Tollens’, Fehling’s, iodoform and 2,4-DNP tests and explain the aldol and Cannizzaro reactions",
        "explain the acidity of carboxylic acids, prepare them from a range of starting materials, and write their characteristic reactions",
    ],
    "sections": [
        {
            "id": "carbonyl-structure-and-preparation",
            "kicker": "8.1",
            "title": "The carbonyl group: structure, names and preparation",
            "blocks": [
                {"t": "p", "h": r"Replace the two hydrogens on a carbon by an oxygen double bond and you have a <b>carbonyl group</b>, $\ce{C=O}$. In an <b>aldehyde</b> the carbonyl carbon carries one hydrogen and one alkyl or aryl group ($\ce{RCHO}$); in a <b>ketone</b> it carries two carbon groups ($\ce{RCOR'}$). The carbon is <b>sp² hybridised</b> and the three groups around it — oxygen, R and H (or R′) — lie in a flat plane. Oxygen is the more electronegative atom, so the $\ce{C=O}$ bond is strongly polar: oxygen is $\delta-$ and carbon is $\delta+$. That exposed, positive character of the carbonyl carbon is the single most useful fact in this chapter."},
                {"t": "key", "title": "Two faces of one polar bond", "h": r"The carbonyl carbon is <b>electrophilic</b> (a target for nucleophiles), while the carbonyl oxygen is <b>nucleophilic</b> (a target for acids and metals). A ketone has two carbon groups around the carbon, so its carbonyl carbon is less positive than that of an aldehyde: alkyl groups push electron density in by the +I effect and also shield the carbon sterically."},
                {"t": "table", "head": ["Structure", "Common name", "IUPAC name"], "rows": [
                    [r"$\ce{HCHO}$", "Formaldehyde", "Methanal"],
                    [r"$\ce{CH3CHO}$", "Acetaldehyde", "Ethanal"],
                    [r"$\ce{CH3CH2CHO}$", "Propionaldehyde", "Propanal"],
                    [r"$\ce{C6H5CHO}$", "Benzaldehyde", "Benzenecarbaldehyde"],
                    [r"$\ce{CH3COCH3}$", "Acetone", "Propanone"],
                    [r"$\ce{CH3COC6H5}$", "Acetophenone", "1-Phenylethanone"],
                    [r"$\ce{C6H5COC6H5}$", "Benzophenone", "Diphenylmethanone"],
                ], "cap": "Common names survive in the laboratory; IUPAC names come from the longest chain containing the carbonyl carbon. In aldehyde-derived names the suffix is <em>-al</em>; in ketone-derived names it is <em>-one</em>, with the carbonyl carbon numbered as low as possible."},
                {"t": "p", "h": r"<b>Preparation by oxidation of alcohols.</b> Primary alcohols give aldehydes, secondary alcohols give ketones. Strong oxidants such as acidified $\ce{KMnO4}$ or $\ce{K2Cr2O7}$ oxidise a primary alcohol all the way to the carboxylic acid, so a milder reagent is needed to stop at the aldehyde: <b>pyridinium chlorochromate (PCC)</b> in $\ce{CH2Cl2}$, or acidified dichromate with immediate distillation of the volatile aldehyde. Secondary alcohols stop cleanly at the ketone."},
                {"t": "list", "items": [
                    r"<b>Ozonolysis of alkenes:</b> alkene + $\ce{O3}$ gives an ozonide; reductive work-up with $\ce{Zn/H2O}$ splits the double bond into two carbonyl compounds — a $\ce{CH2}$ becomes methanal, a $\ce{CH}$ becomes an aldehyde and a fully substituted carbon becomes a ketone.",
                    r"<b>Hydration of alkynes:</b> alkynes add water across the triple bond in the presence of $\ce{Hg^2+}$ and dilute $\ce{H2SO4}$ (Markovnikov addition) to give an enol that tautomerises to a ketone; ethyne gives ethanal.",
                    r"<b>Rosenmund reduction:</b> an acid chloride is reduced to an aldehyde by $\ce{H2}$ over palladium poisoned with barium sulphate ($\ce{Pd/BaSO4}$). The poisoning stops reduction at the aldehyde stage; acid chlorides are the only class reduced this way.",
                    r"<b>Stephen reduction:</b> a nitrile is reduced by $\ce{SnCl2/HCl}$ to an aldimine hydrochloride, which hydrolyses on work-up to the aldehyde: $\ce{RCN -> RCH=NH.HCl -> RCHO}$.",
                    r"<b>From acid chlorides with dialkylcadmium:</b> $\ce{2RCOCl + R'2Cd -> 2RCOR' + CdCl2}$ gives a ketone; the organocadmium reagent is less reactive than a Grignard reagent and does not attack the ketone product.",
                    r"<b>Friedel–Crafts acylation:</b> benzene + $\ce{RCOCl}$ with anhydrous $\ce{AlCl3}$ gives an aromatic ketone; anisole and other activated rings also work, but strongly deactivated rings and aniline do not.",
                ]},
                {"t": "tip", "title": "Exam tip: pick the reagent, not just the product", "h": r"To make <b>ethanal</b> from ethanol, use PCC in $\ce{CH2Cl2}$ (or acidified $\ce{K2Cr2O7}$ with distillation). To make <b>ethanoic acid</b>, use excess acidified $\ce{K2Cr2O7}$ or $\ce{KMnO4}$ under reflux. The same alcohol, different conditions, different oxidation state."},
                {"t": "check", "q": r"Which reagent converts ethanol into ethanal in good yield without oxidising it further to ethanoic acid?", "opts": ["Excess acidified $\\ce{K2Cr2O7}$ under reflux", "PCC in $\\ce{CH2Cl2}$", "Excess acidified $\\ce{KMnO4}$", "Concentrated $\\ce{H2SO4}$ at 443 K"], "ans": 1, "why": r"PCC (pyridinium chlorochromate) is a mild oxidant that stops at the aldehyde. Acidified dichromate or permanganate continues to the carboxylic acid. Concentrated sulphuric acid at 443 K dehydrates ethanol to ethene."},
            ],
        },
        {
            "id": "nucleophilic-addition",
            "kicker": "8.2",
            "title": "Nucleophilic addition to the carbonyl group",
            "blocks": [
                {"t": "p", "h": r"The characteristic reaction of aldehydes and ketones is <b>nucleophilic addition</b>. A nucleophile uses a lone pair to attack the $\delta+$ carbonyl carbon, and the pair of electrons in the $\ce{C=O}$ π bond shifts onto oxygen. The product is a tetrahedral alkoxide-like ion, which takes a proton from the medium to give an alcohol or a substituted product. Because the attack can come from either face of the flat carbonyl group, the mechanism explains both the products and the stereochemistry."},
                {"t": "fig", "cap": r"The polarised carbonyl group and nucleophilic attack. The sp² carbon and its three partners are planar; a nucleophile approaches the $\delta+$ carbon from above or below the plane, and the π electrons move onto the $\delta-$ oxygen.", "svg": r'''<svg class="fg" viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Polarised carbonyl group with a nucleophile attacking the carbonyl carbon from above the plane">
  <defs>
    <marker id="c08-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0 0 L10 5 L0 10 Z" fill="var(--accent)"/>
    </marker>
  </defs>
  <ellipse cx="300" cy="160" rx="190" ry="62" fill="rgba(194,37,92,0.07)" stroke="var(--accent)" stroke-width="1.6" stroke-dasharray="6 7"/>
  <text x="300" y="258" text-anchor="middle" class="note" style="fill:var(--accent)">plane of the sp² carbonyl group</text>
  <line x1="291" y1="92" x2="291" y2="128" stroke="currentColor" stroke-width="3.2"/>
  <line x1="309" y1="92" x2="309" y2="128" stroke="currentColor" stroke-width="3.2"/>
  <circle cx="300" cy="66" r="24" class="soft"/>
  <text x="300" y="74" text-anchor="middle" class="big">O</text>
  <circle cx="300" cy="152" r="24" class="accfill"/>
  <text x="300" y="160" text-anchor="middle" class="big">C</text>
  <line x1="280" y1="164" x2="222" y2="186" class="line"/>
  <line x1="320" y1="164" x2="378" y2="186" class="line"/>
  <circle cx="204" cy="192" r="22" class="paper"/>
  <text x="204" y="200" text-anchor="middle" class="big">R</text>
  <circle cx="396" cy="192" r="22" class="paper"/>
  <text x="396" y="200" text-anchor="middle" class="big">R′</text>
  <text x="252" y="138" class="lbl" style="fill:var(--accent)">δ+</text>
  <text x="332" y="56" class="lbl" style="fill:var(--accent)">δ−</text>
  <path d="M318 106 C 336 104 342 94 342 80" class="acc" marker-end="url(#c08-arrow)"/>
  <text x="438" y="48" class="lbl">Nu⁻ approaches</text>
  <circle cx="438" cy="92" r="30" class="accfill"/>
  <text x="438" y="100" text-anchor="middle" class="big">Nu⁻</text>
  <path d="M406 112 C 380 128 348 140 328 148" class="acc" marker-end="url(#c08-arrow)"/>
  <path d="M438 130 C 438 198 380 252 318 268" class="accd" marker-end="url(#c08-arrow)"/>
  <text x="470" y="178" class="note">attack from below</text>
  <text x="470" y="200" class="note">the plane too</text>
  <text x="66" y="300" class="lbl-s">π electrons shift to oxygen</text>
  <text x="574" y="300" text-anchor="end" class="lbl-s">carbon is δ+ and electrophilic</text>
</svg>'''},
                {"t": "steps", "items": [
                    {"h": r"<b>Step 1 — attack.</b> The nucleophile $\ce{Nu-}$ donates a lone pair to the $\delta+$ carbonyl carbon; the $\ce{C=O}$ π bond breaks and both electrons move onto oxygen."},
                    {"h": r"<b>Step 2 — tetrahedral intermediate.</b> The carbon becomes sp³ and carries an $\ce{O-}$ group and the new bond to Nu."},
                    {"h": r"<b>Step 3 — protonation.</b> The alkoxide oxygen picks up a proton from water, an alcohol or an acid in the medium, giving $\ce{RR'C(OH)(Nu)}$."},
                    {"h": r"<b>With a Grignard reagent</b> ($\ce{RMgX}$), the carbon–magnesium bond supplies the nucleophilic carbon; an aqueous work-up then protonates the alkoxide. The reaction cannot be run in water or ethanol because the Grignard reagent would be destroyed by protic solvent."},
                ]},
                {"t": "p", "h": r"<b>Relative reactivity.</b> Aldehydes are more reactive than ketones for two reasons. <em>Sterically</em>, a ketone has two bulky carbon groups beside the carbonyl carbon, shielding it; an aldehyde has only one. <em>Electronically</em>, the two alkyl groups of a ketone release electron density (+I), reducing the positive charge on the carbonyl carbon, whereas an aldehyde has a hydrogen or one group. Among aldehydes, methanal is the most reactive, and aromatic aldehydes such as benzaldehyde are less reactive than aliphatic ones because the ring donates electron density to the carbonyl carbon by resonance."},
                {"t": "table", "head": ["Nucleophile / reagent", "Product", "Key use or observation"], "rows": [
                    [r"$\ce{HCN}$", "Cyanohydrin, $\\ce{RCH(OH)CN}$", "Hydrolysis gives an α-hydroxy acid; adds one carbon"],
                    [r"$\ce{NaHSO3}$", "Bisulphite addition product, $\\ce{RCH(OH)SO3Na}$", "Crystalline solid; aldehydes and methyl ketones only; used to purify"],
                    [r"$\ce{ROH}$ / dry $\ce{HCl}$", "Hemiacetal then acetal (ketal from a ketone)", "Protecting group; reversed by aqueous acid"],
                    [r"$\ce{NH2OH}$", "Oxime, $\\ce{RCH=NOH}$", "Used to identify the carbonyl; hydrolysis returns the carbonyl"],
                    [r"$\ce{NH2NH2}$ / $\ce{C6H5NHNH2}$", "Hydrazone / phenylhydrazone", "Phenylhydrazone is crystalline; useful for identification"],
                    [r"2,4-DNP ($\ce{NH2NH-}$)", "2,4-Dinitrophenylhydrazone", "Orange-yellow precipitate — test for a carbonyl group"],
                ], "cap": r"Ammonia derivatives condense with the carbonyl group: the $\ce{C=O}$ oxygen is lost as water and a $\ce{C=N-Z}$ bond forms. The reaction is acid-catalysed (pH about 4–5)."},
                {"t": "key", "title": "The bisulphite trick", "h": r"Sodium bisulphite adds only to <b>aldehydes and methyl ketones</b>; most other ketones are too hindered. The crystalline addition product can be filtered off, washed and then decomposed with dilute acid or alkali to recover the pure aldehyde or methyl ketone. That is how chemists purify a liquid carbonyl compound contaminated with non-carbonyl impurities."},
                {"t": "p", "h": r"<b>Reduction.</b> Carbonyl compounds are reduced to alcohols by $\ce{LiAlH4}$, $\ce{NaBH4}$ or catalytic hydrogenation ($\ce{H2/Ni}$). $\ce{NaBH4}$ is milder and reduces only aldehydes and ketones, leaving esters and amides alone; $\ce{LiAlH4}$ also reduces acids, esters, amides and nitriles. To remove the oxygen altogether and obtain an alkane, use the <b>Clemmensen reduction</b> ($\ce{Zn-Hg}$ / concentrated $\ce{HCl}$), which works in acid, or the <b>Wolff–Kishner reduction</b> ($\ce{NH2NH2}$, $\ce{KOH}$ in ethylene glycol, heat), which works in base. Choose Clemmensen for acid-stable compounds and Wolff–Kishner for alkali-stable ones."},
                {"t": "ex", "title": "Predicting products from the reagent", "q": r"Predict the major organic product in each case, giving a reason: (a) $\ce{CH3CHO + HCN ->}$ (b) $\ce{CH3COCH3 + NaHSO3 ->}$ (c) $\ce{C6H5CHO + CH3MgBr ->}$ followed by acid hydrolysis (d) $\ce{CH3CHO}$ heated with $\ce{Zn-Hg}$ and concentrated $\ce{HCl}$.", "steps": [
                    {"h": r"<b>(a)</b> HCN adds across the carbonyl: $\ce{CH3CHO + HCN -> CH3CH(OH)CN}$ — 2-hydroxypropanenitrile (acetaldehyde cyanohydrin)."},
                    {"h": r"<b>(b)</b> Acetone is a methyl ketone, so it forms the bisulphite addition compound $\ce{CH3C(OH)(SO3Na)CH3}$; the product is a crystalline solid."},
                    {"h": r"<b>(c)</b> The Grignard reagent supplies $\ce{CH3-}$ to the carbonyl carbon. After hydrolysis, $\ce{C6H5CHO}$ gives the secondary alcohol $\ce{C6H5CH(OH)CH3}$ (1-phenylethanol)."},
                    {"h": r"<b>(d)</b> $\ce{Zn-Hg/HCl}$ is the Clemmensen reduction: it replaces the carbonyl oxygen by two hydrogens, giving ethane, $\ce{CH3CHO + 4[H] -> CH3CH3 + H2O}$."},
                ], "ans": r"(a) $\ce{CH3CH(OH)CN}$ (b) $\ce{CH3C(OH)(SO3Na)CH3}$ (c) $\ce{C6H5CH(OH)CH3}$ (d) $\ce{CH3CH3}$."},
                {"t": "warn", "title": "Common slip", "h": r"<b>Formaldehyde + Grignard reagent</b> gives a <em>primary</em> alcohol ($\ce{HCHO + RMgX -> RCH2OH}$), any other aldehyde gives a <em>secondary</em> alcohol, and a ketone gives a <em>tertiary</em> alcohol. Also, $\ce{NaBH4}$ cannot reduce a carboxylic acid or an ester — that needs $\ce{LiAlH4}$."},
            ],
        },
        {
            "id": "oxidation-and-distinguishing-tests",
            "kicker": "8.3",
            "title": "Oxidation, the iodoform reaction and distinguishing tests",
            "blocks": [
                {"t": "p", "h": r"Aldehydes are easily oxidised to carboxylic acids because the carbonyl carbon still carries a hydrogen. Two mild alkaline reagents make this visible. <b>Tollens’ reagent</b> is an ammoniacal solution of silver nitrate, containing the complex ion $\ce{[Ag(NH3)2]+}$. On warming with an aldehyde it is reduced to metallic silver, which deposits as a mirror: $\ce{RCHO + 2[Ag(NH3)2]+ + 3OH- -> RCOO- + 2Ag + 4NH3 + 2H2O}$. <b>Fehling’s solution</b> (a mixture of Fehling A, aqueous $\ce{CuSO4}$, and Fehling B, alkaline sodium potassium tartrate) gives a red precipitate of copper(I) oxide with <em>aliphatic</em> aldehydes: $\ce{RCHO + 2Cu^2+ + 5OH- -> RCOO- + Cu2O + 3H2O}$. <b>Benedict’s solution</b> works on the same principle using a citrate–carbonate buffer and is used to test for glucose in urine."},
                {"t": "fig", "cap": r"A practical route through the carbonyl tests. Start with 2,4-DNP to confirm a carbonyl group, then separate aldehyde from ketone with Tollens’ reagent, and use the iodoform test for a $\ce{CH3CO-}$ or $\ce{CH3CH(OH)-}$ group. Fehling’s solution responds to aliphatic aldehydes but not to benzaldehyde.", "svg": r'''<svg class="fg" viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Flowchart of tests that distinguish aldehydes and ketones">
  <defs>
    <marker id="c08-flow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0 0 L10 5 L0 10 Z" fill="currentColor"/>
    </marker>
  </defs>
  <rect x="228" y="18" width="184" height="46" rx="14" class="accfill"/>
  <text x="320" y="46" text-anchor="middle" class="lbl">Unknown carbonyl compound</text>
  <line x1="320" y1="64" x2="320" y2="92" class="line" marker-end="url(#c08-flow)"/>
  <rect x="228" y="94" width="184" height="46" rx="14" class="paper"/>
  <text x="320" y="116" text-anchor="middle" class="lbl">2,4-DNP reagent</text>
  <text x="420" y="114" class="lbl-s">orange-yellow ppt</text>
  <text x="420" y="131" class="note">confirms C=O</text>
  <line x1="320" y1="140" x2="320" y2="168" class="line" marker-end="url(#c08-flow)"/>
  <rect x="228" y="170" width="184" height="44" rx="14" class="hi"/>
  <text x="320" y="197" text-anchor="middle" class="lbl">Tollens’ reagent, warm</text>
  <line x1="228" y1="192" x2="118" y2="192" class="line" marker-end="url(#c08-flow)"/>
  <line x1="412" y1="192" x2="520" y2="192" class="line" marker-end="url(#c08-flow)"/>
  <rect x="24" y="166" width="96" height="52" rx="12" class="accfill"/>
  <text x="72" y="187" text-anchor="middle" class="lbl">Silver mirror</text>
  <text x="72" y="205" text-anchor="middle" class="lbl-s">aldehyde</text>
  <rect x="518" y="166" width="100" height="52" rx="12" class="paper"/>
  <text x="568" y="187" text-anchor="middle" class="lbl">No mirror</text>
  <text x="568" y="205" text-anchor="middle" class="lbl-s">ketone</text>
  <line x1="72" y1="218" x2="72" y2="246" class="line" marker-end="url(#c08-flow)"/>
  <line x1="568" y1="218" x2="568" y2="246" class="line" marker-end="url(#c08-flow)"/>
  <rect x="14" y="248" width="124" height="60" rx="12" class="paper"/>
  <text x="76" y="272" text-anchor="middle" class="lbl">Fehling’s test</text>
  <text x="76" y="290" text-anchor="middle" class="lbl-s">aliphatic only</text>
  <rect x="500" y="248" width="128" height="60" rx="12" class="paper"/>
  <text x="564" y="270" text-anchor="middle" class="lbl">Iodoform test</text>
  <text x="564" y="287" text-anchor="middle" class="lbl-s">CH3CO– or CH3CH(OH)–</text>
  <text x="564" y="302" text-anchor="middle" class="note">yellow CHI3</text>
  <rect x="228" y="248" width="184" height="60" rx="12" class="paper"/>
  <text x="320" y="270" text-anchor="middle" class="lbl">NaHSO3</text>
  <text x="320" y="287" text-anchor="middle" class="lbl-s">aldehydes + methyl ketones</text>
  <text x="320" y="302" text-anchor="middle" class="note">crystalline adduct</text>
</svg>'''},
                {"t": "table", "head": ["Test", "What you add and do", "Positive observation", "What it tells you"], "rows": [
                    ["Tollens’ test", r"Ammoniacal $\ce{AgNO3}$, warm", "Silver mirror", "Aldehyde (both aliphatic and aromatic)"],
                    ["Fehling’s test", r"$\ce{CuSO4}$ + alkaline tartrate, heat", "Red ppt of $\\ce{Cu2O}$", "Aliphatic aldehyde; benzaldehyde gives no red ppt"],
                    ["Iodoform test", r"$\ce{I2}$ in $\ce{NaOH}$, warm", "Yellow ppt of $\\ce{CHI3}$", r"Methyl ketone or $\ce{CH3CH(OH)-}$ compound; also ethanol and acetaldehyde"],
                    ["2,4-DNP test", "2,4-Dinitrophenylhydrazine", "Orange-yellow ppt", "Presence of a carbonyl group"],
                    ["Benedict’s test", "Benedict’s solution, heat", "Red ppt", "Reducing sugar such as glucose"],
                ], "cap": "No single test is enough on its own. Combine the observations: for example, a compound that gives a silver mirror and a yellow iodoform precipitate is acetaldehyde."},
                {"t": "p", "h": r"<b>Why the iodoform test works.</b> Hydrogens on a carbon next to a carbonyl group (α-hydrogens) are acidic because the resulting carbanion is stabilised by resonance with the carbonyl group. In methyl ketones and in compounds containing $\ce{CH3CH(OH)-}$, the methyl group is oxidised stepwise by iodine in alkali to give $\ce{CHI3}$ (iodoform), a yellow precipitate: $\ce{CH3COCH3 + 3I2 + 4NaOH -> CHI3 + CH3COONa + 3NaI + 3H2O}$. Ethanal and ethanol also give the test; propanal, benzaldehyde and benzophenone do not."},
                {"t": "p", "h": r"<b>Aldol condensation.</b> In dilute aqueous NaOH, two molecules of an aldehyde or ketone with α-hydrogens combine. The α-carbon of one molecule (as its enolate) attacks the carbonyl carbon of the other, giving a <b>β-hydroxy aldehyde or ketone</b> (an aldol). On heating, it loses water to give an <b>α,β-unsaturated carbonyl compound</b>: $\ce{2CH3CHO -> CH3CH(OH)CH2CHO -> CH3CH=CHCHO + H2O}$. The product is crotonaldehyde, and the process is called aldol condensation because an aldehyde and an alcohol are joined before dehydration."},
                {"t": "fig", "cap": r"Aldol condensation of two ethanal molecules. Dilute alkali removes an α-hydrogen to give a resonance-stabilised enolate; its α-carbon attacks the carbonyl carbon of a second ethanal; protonation gives 3-hydroxybutanal, which dehydrates on heating to but-2-enal.", "svg": r'''<svg class="fg" viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Mechanism of aldol condensation of ethanal">
  <defs>
    <marker id="c08-ald" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0 0 L10 5 L0 10 Z" fill="var(--accent)"/>
    </marker>
  </defs>
  <rect x="18" y="26" width="184" height="76" rx="14" class="soft"/>
  <text x="110" y="54" text-anchor="middle" class="lbl">1. Ethanal + OH⁻</text>
  <text x="110" y="76" text-anchor="middle" class="math">CH₃–CH=O</text>
  <text x="110" y="93" text-anchor="middle" class="lbl-s" style="fill:var(--accent)">α-H removed</text>
  <path d="M206 64 H250" class="acc" marker-end="url(#c08-ald)"/>
  <rect x="254" y="20" width="150" height="88" rx="14" class="accfill"/>
  <text x="329" y="46" text-anchor="middle" class="lbl">enolate ion</text>
  <text x="329" y="72" text-anchor="middle" class="math">⁻CH₂–CH=O</text>
  <text x="329" y="94" text-anchor="middle" class="lbl-s">resonance stabilised</text>
  <path d="M408 64 H452" class="acc" marker-end="url(#c08-ald)"/>
  <rect x="456" y="20" width="166" height="88" rx="14" class="paper"/>
  <text x="539" y="48" text-anchor="middle" class="lbl">attacks second</text>
  <text x="539" y="68" text-anchor="middle" class="lbl">ethanal molecule</text>
  <text x="539" y="92" text-anchor="middle" class="math">CH₃–CH=O</text>
  <path d="M539 110 V146" class="acc" marker-end="url(#c08-ald)"/>
  <text x="550" y="134" class="lbl-s">protonation</text>
  <rect x="350" y="150" width="272" height="72" rx="14" class="hi"/>
  <text x="486" y="178" text-anchor="middle" class="lbl">β-hydroxy aldehyde (aldol)</text>
  <text x="486" y="204" text-anchor="middle" class="math">CH₃–CH(OH)–CH₂–CHO</text>
  <path d="M350 186 H300" class="acc" marker-end="url(#c08-ald)"/>
  <text x="296" y="160" text-anchor="end" class="lbl-s">heat, –H₂O</text>
  <rect x="18" y="150" width="276" height="72" rx="14" class="accfill"/>
  <text x="156" y="178" text-anchor="middle" class="lbl">but-2-enal</text>
  <text x="156" y="204" text-anchor="middle" class="math">CH₃–CH=CH–CHO</text>
  <rect x="18" y="252" width="604" height="64" rx="14" class="paper"/>
  <text x="36" y="278" class="lbl-s">Why α-H is acidic: the C–H bond breaks and the electron pair is stabilised by the C=O group;</text>
  <text x="36" y="300" class="lbl-s">the enolate is the nucleophile that attacks the second carbonyl carbon.</text>
</svg>'''},
                {"t": "p", "h": r"<b>Cannizzaro reaction.</b> Aldehydes with <em>no</em> α-hydrogen cannot form an enolate, so they do not undergo aldol condensation. Instead, in <b>concentrated</b> NaOH they undergo a disproportionation: two molecules of the aldehyde react, one is reduced to an alcohol and the other is oxidised to a carboxylate. Formaldehyde gives methanol and sodium formate; benzaldehyde gives benzyl alcohol and sodium benzoate: $\ce{2C6H5CHO + NaOH -> C6H5CH2OH + C6H5COONa}$. The mechanism involves a hydride shift from the intermediate alkoxide to a second carbonyl molecule."},
                {"t": "ex", "title": "Which reaction — aldol, Cannizzaro or iodoform?", "q": r"For each compound, state whether it gives (i) an aldol condensation with dilute NaOH, (ii) a Cannizzaro reaction with concentrated NaOH, (iii) a positive iodoform test: (a) $\ce{CH3CHO}$ (b) $\ce{HCHO}$ (c) $\ce{C6H5CHO}$ (d) $\ce{CH3COCH3}$ (e) $\ce{(CH3)3CCHO}$.", "steps": [
                    {"h": r"<b>First look for α-hydrogen.</b> A carbonyl compound undergoes aldol condensation only if it has at least one α-H. (a) $\ce{CH3CHO}$ has three α-H; (d) acetone has six α-H. Both give aldol products with dilute NaOH."},
                    {"h": r"<b>No α-H means Cannizzaro.</b> (b) Methanal has no α-carbon at all, (c) benzaldehyde has no α-H on the ring carbon, and (e) 2,2-dimethylpropanal has a quaternary α-carbon with no hydrogen. All three undergo Cannizzaro reaction with concentrated NaOH."},
                    {"h": r"<b>Iodoform needs $\ce{CH3CO-}$ or $\ce{CH3CH(OH)-}$.</b> (a) Acetaldehyde has a $\ce{CH3CO-}$ group → positive. (d) Acetone has two such groups → positive. The others lack the methyl carbonyl unit → negative."},
                ], "ans": r"(a) aldol + iodoform; (b) Cannizzaro; (c) Cannizzaro; (d) aldol + iodoform; (e) Cannizzaro. No single compound gives all three."},
                {"t": "formula", "tex": r"n(\ce{Ag}) = 2\,n(\ce{-CHO}) \qquad n(\ce{CHI3}) = n(\ce{CH3CO-})", "note": r"Useful mole ratios: each mole of aldehyde reduces two moles of $\ce{[Ag(NH3)2]+}$ to two moles of Ag, and each mole of a methyl ketone gives one mole of $\ce{CHI3}$. For example, $0.10\ \text{mol}$ of ethanal can deposit up to $0.20\ \text{mol}$ of silver."},
                {"t": "recall", "q": r"Why are the α-hydrogens of aldehydes and ketones acidic, and why does this matter in the aldol reaction?", "a": r"An α-hydrogen is next to the electron-withdrawing carbonyl group. Removing it as $\ce{H+}$ leaves a carbanion whose negative charge is delocalised onto the carbonyl oxygen, so the conjugate base (an enolate) is resonance-stabilised. In dilute alkali the enolate forms and its α-carbon attacks the carbonyl carbon of another molecule — the first step of aldol condensation."},
                {"t": "check", "q": r"Which compound gives both a silver mirror with Tollens’ reagent and a yellow precipitate with iodine and alkali?", "opts": ["Propanone", "Propanal", "Ethanal", "Benzaldehyde"], "ans": 2, "why": r"Ethanal ($\ce{CH3CHO}$) has an aldehydic group (so it reduces Tollens’ reagent) and a $\ce{CH3CO-}$ unit (so it gives iodoform). Propanone gives iodoform only; propanal and benzaldehyde give Tollens’ only (benzaldehyde also does not give Fehling’s)."},
            ],
        },
        {
            "id": "carboxylic-acids-acidity-and-reactions",
            "kicker": "8.4",
            "title": "Carboxylic acids: acidity and characteristic reactions",
            "blocks": [
                {"t": "p", "h": r"A <b>carboxylic acid</b> contains the carboxyl group $\ce{-COOH}$: a carbonyl group and a hydroxyl group on the same carbon. The name comes from the parent alkane by replacing the final <em>-e</em> with <em>-oic acid</em> (methanoic acid, ethanoic acid, propanoic acid) or by adding <em>-carboxylic acid</em> when the group is attached to a ring (cyclohexanecarboxylic acid, benzene-1,4-dicarboxylic acid). In the solid, liquid and even the vapour, two molecules join through two hydrogen bonds to form a <b>dimer</b>. That dimerisation raises boiling points well above those of alcohols and aldehydes of similar molar mass."},
                {"t": "p", "h": r"<b>Why carboxylic acids are so acidic.</b> Water, alcohols and even phenols lose a proton with difficulty; carboxylic acids lose the carboxyl proton readily ($K_a$ around $10^{-5}$). The reason is the <b>carboxylate ion</b> left behind. The two carbon–oxygen bonds become equivalent, with the negative charge shared over both oxygens, and the two resonance structures are identical in energy. In a phenoxide ion the charge is spread over the ring but the contributing structures are not equivalent, so the ion is less stable. The aryl and alkyl groups on the acid also matter: electron-withdrawing groups stabilise the carboxylate ion and make the acid stronger."},
                {"t": "fig", "cap": r"Resonance stabilisation of the carboxylate ion. The two contributing structures are equivalent, with the negative charge shared equally by both oxygens — the structural reason a carboxylic acid is a far stronger acid than an alcohol or a phenol.", "svg": r'''<svg class="fg" viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Two equivalent resonance structures of the carboxylate ion">
  <defs>
    <marker id="c08-res" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0 0 L10 5 L0 10 Z" fill="var(--accent)"/>
    </marker>
  </defs>
  <rect x="24" y="48" width="252" height="176" rx="18" class="paper"/>
  <rect x="364" y="48" width="252" height="176" rx="18" class="paper"/>
  <text x="150" y="82" text-anchor="middle" class="lbl">Resonance structure 1</text>
  <text x="490" y="82" text-anchor="middle" class="lbl">Resonance structure 2</text>
  <circle cx="100" cy="176" r="22" class="soft"/>
  <text x="100" y="184" text-anchor="middle" class="big">R</text>
  <circle cx="170" cy="176" r="22" class="accfill"/>
  <text x="170" y="184" text-anchor="middle" class="big">C</text>
  <line x1="122" y1="176" x2="148" y2="176" class="line"/>
  <circle cx="238" cy="132" r="21" class="soft"/>
  <text x="238" y="140" text-anchor="middle" class="big">O</text>
  <circle cx="238" cy="220" r="21" class="hi"/>
  <text x="238" y="228" text-anchor="middle" class="big">O</text>
  <line x1="186" y1="164" x2="222" y2="140" stroke="currentColor" stroke-width="3"/>
  <line x1="192" y1="174" x2="228" y2="150" stroke="currentColor" stroke-width="3"/>
  <line x1="186" y1="188" x2="216" y2="206" class="line"/>
  <text x="264" y="228" class="lbl" style="fill:var(--accent)">−</text>
  <circle cx="440" cy="176" r="22" class="soft"/>
  <text x="440" y="184" text-anchor="middle" class="big">R</text>
  <circle cx="510" cy="176" r="22" class="accfill"/>
  <text x="510" y="184" text-anchor="middle" class="big">C</text>
  <line x1="462" y1="176" x2="488" y2="176" class="line"/>
  <circle cx="578" cy="132" r="21" class="hi"/>
  <text x="578" y="140" text-anchor="middle" class="big">O</text>
  <circle cx="578" cy="220" r="21" class="soft"/>
  <text x="578" y="228" text-anchor="middle" class="big">O</text>
  <line x1="526" y1="164" x2="556" y2="142" class="line"/>
  <line x1="532" y1="176" x2="562" y2="154" stroke="currentColor" stroke-width="3"/>
  <line x1="526" y1="188" x2="562" y2="206" stroke="currentColor" stroke-width="3"/>
  <line x1="532" y1="178" x2="568" y2="196" stroke="currentColor" stroke-width="3"/>
  <text x="604" y="140" class="lbl" style="fill:var(--accent)">−</text>
  <path d="M300 112 C 330 90 344 90 368 106" class="acc" marker-end="url(#c08-res)"/>
  <text x="320" y="252" text-anchor="middle" class="lbl">equivalent structures, equal energy</text>
  <text x="320" y="276" text-anchor="middle" class="lbl-s">negative charge shared over two oxygens</text>
  <rect x="120" y="294" width="400" height="34" rx="12" class="hi"/>
  <text x="320" y="316" text-anchor="middle" class="lbl">carboxylate ion: stabilised ⇒ strong acid</text>
</svg>'''},
                {"t": "formula", "tex": r"K_a = \frac{[\ce{H3O+}][\ce{RCOO-}]}{[\ce{RCOOH}]} \qquad \mathrm{p}K_a = -\log_{10} K_a", "note": r"For a carboxylic acid in water the equilibrium lies well to the left, but $K_a$ is about $10^{-5}$ — roughly a million million times larger than for an alcohol. A <b>smaller pK<sub>a</sub></b> means a stronger acid."},
                {"t": "table", "head": ["Acid", "Formula", "pKₐ (approx.)", "Reason for its acidity"], "rows": [
                    ["Formic acid", r"$\ce{HCOOH}$", "3.75", "No electron-releasing alkyl group; H is small"],
                    ["Acetic acid", r"$\ce{CH3COOH}$", "4.76", "Methyl group releases electrons (+I), destabilising the anion"],
                    ["Chloroacetic acid", r"$\ce{ClCH2COOH}$", "2.86", "Cl withdraws electrons (−I), stabilising the anion"],
                    ["Dichloroacetic acid", r"$\ce{Cl2CHCOOH}$", "1.29", "Two chlorine atoms withdraw still more strongly"],
                    ["Trichloroacetic acid", r"$\ce{Cl3CCOOH}$", "0.65", "Three chlorines; one of the strongest organic acids"],
                    ["Benzoic acid", r"$\ce{C6H5COOH}$", "4.20", "Phenyl group withdraws weakly by −I and +R"],
                    ["Phenol (for comparison)", r"$\ce{C6H5OH}$", "9.98", "Phenoxide ion is delocalised but less stable than a carboxylate"],
                ], "cap": "Order of acidity: $\\ce{Cl3CCOOH} > \\ce{Cl2CHCOOH} > \\ce{ClCH2COOH} > \\ce{HCOOH} > \\ce{C6H5COOH} > \\ce{CH3COOH} \\gg \\ce{C6H5OH}$. Each electron-withdrawing substituent near the carboxyl group increases acidity; electron-releasing groups decrease it."},
                {"t": "p", "h": r"<b>Formation of esters (esterification).</b> A carboxylic acid and an alcohol react in the presence of a little concentrated $\ce{H2SO4}$ to give an ester and water: $\ce{CH3COOH + C2H5OH <=> CH3COOC2H5 + H2O}$. The acid protonates the carbonyl oxygen, making the carbonyl carbon more electrophilic; the alcohol attacks it, a proton is transferred, water is expelled and the ester is formed. The reaction is reversible, so the yield of ester is improved by removing water as it forms (for example, with concentrated $\ce{H2SO4}$) or by using an excess of one reactant."},
                {"t": "formula", "tex": r"K = \frac{[\ce{CH3COOC2H5}][\ce{H2O}]}{[\ce{CH3COOH}][\ce{C2H5OH}]}", "note": r"The esterification equilibrium constant is about 4 at room temperature. Adding alcohol pushes the position of equilibrium to the right; removing water pulls it further to the right by Le Chatelier’s principle."},
                {"t": "list", "items": [
                    r"<b>Acid anhydride:</b> on heating with a dehydrating agent such as $\ce{P2O5}$, two acid molecules lose water: $\ce{2CH3COOH -> (CH3CO)2O + H2O}$.",
                    r"<b>Acid chloride:</b> with $\ce{SOCl2}$, $\ce{PCl5}$ or $\ce{PCl3}$. Thionyl chloride is preferred because the other products, $\ce{SO2}$ and $\ce{HCl}$, are gases and escape: $\ce{CH3COOH + SOCl2 -> CH3COCl + SO2 + HCl}$.",
                    r"<b>Amide:</b> with ammonia the acid first forms the ammonium salt, which loses water on heating: $\ce{CH3COOH + NH3 -> CH3COONH4 -> CH3CONH2 + H2O}$.",
                    r"<b>Reduction:</b> $\ce{LiAlH4}$ (not $\ce{NaBH4}$) reduces a carboxylic acid to a primary alcohol: $\ce{CH3COOH -> CH3CH2OH}$.",
                    r"<b>HVZ reaction:</b> with $\ce{Cl2}$ or $\ce{Br2}$ in the presence of red phosphorus, an α-hydrogen is replaced by halogen: $\ce{CH3CH2COOH + Br2 -> CH3CHBrCOOH + HBr}$ (2-bromopropanoic acid).",
                    r"<b>Decarboxylation:</b> the sodium salt heated with soda lime (NaOH and CaO) loses carbon dioxide: $\ce{CH3COONa + NaOH -> CH4 + Na2CO3}$. In <b>Kolbe’s electrolysis</b>, aqueous sodium acetate is electrolysed to give ethane at the anode: $\ce{2CH3COONa + 2H2O -> CH3CH3 + 2CO2 + H2 + 2NaOH}$.",
                ]},
                {"t": "ex", "title": "Ranking acid strength with a reason for every step", "q": r"Arrange the following in increasing order of acidity and justify the order: $\ce{CH3COOH}$, $\ce{ClCH2COOH}$, $\ce{CCl3COOH}$, $\ce{C6H5COOH}$, $\ce{HCOOH}$.", "steps": [
                    {"h": r"<b>Use the pK<sub>a</sub> data.</b> Approximate values: $\ce{CH3COOH}$ 4.76, $\ce{C6H5COOH}$ 4.20, $\ce{HCOOH}$ 3.75, $\ce{ClCH2COOH}$ 2.86, $\ce{CCl3COOH}$ 0.65. Smaller pK<sub>a</sub> means stronger acid."},
                    {"h": r"<b>Acetic acid is the weakest</b> in this set: its methyl group releases electrons (+I) and destabilises the carboxylate ion."},
                    {"h": r"<b>Benzoic acid is next.</b> The phenyl group withdraws electron density overall (−I) relative to a methyl group, so benzoate is a little more stable than acetate, but not as stabilised as formate, where the group attached to the carboxyl is only hydrogen."},
                    {"h": r"<b>Formic acid is stronger than benzoic acid</b> because there is no alkyl or aryl group pushing electrons in; the carboxyl carbon is more positive."},
                    {"h": r"<b>Chloroacetic acid is stronger still:</b> the electronegative chlorine pulls electron density through the σ bonds (−I), stabilising the anion. In $\ce{CCl3COOH}$ three chlorines act together, so trichloroacetic acid is the strongest of the set."},
                ], "ans": r"$\ce{CH3COOH} < \ce{C6H5COOH} < \ce{HCOOH} < \ce{ClCH2COOH} < \ce{CCl3COOH}$ (increasing acidity)."},
                {"t": "tip", "title": "Exam tip: Thionyl chloride beats phosphorus chlorides", "h": r"$\ce{SOCl2}$ is the reagent of choice for making an acid chloride because $\ce{SO2}$ and $\ce{HCl}$ are gases and leave the reaction mixture, driving the reaction to completion and giving a purer product. $\ce{PCl5}$ and $\ce{PCl3}$ leave phosphorus oxychloride or phosphorous acid behind, which must be separated."},
            ],
        },
        {
            "id": "preparation-and-important-acids",
            "kicker": "8.5",
            "title": "Preparing carboxylic acids, and three acids worth knowing",
            "blocks": [
                {"t": "p", "h": r"Most carboxylic acids are made by one of four routes. <b>Oxidation</b> of a primary alcohol or an aldehyde with acidified $\ce{K2Cr2O7}$ or $\ce{KMnO4}$ gives the acid; side-chain oxidation of an alkylbenzene (toluene with hot alkaline $\ce{KMnO4}$ followed by acidification) gives benzoic acid. <b>Hydrolysis of a nitrile</b>, made from an alkyl halide and $\ce{KCN}$, adds one carbon and gives the acid: $\ce{CH3CN + 2H2O + H+ -> CH3COOH + NH4+}$. <b>Reaction of a Grignard reagent with carbon dioxide</b> gives one more carbon than the halide: $\ce{C6H5MgBr + CO2 -> C6H5COOMgBr}$, and hydrolysis with dilute acid ($\ce{H3O+}$) then gives benzoic acid, $\ce{C6H5COOH}$. And <b>hydrolysis of an ester or an amide</b> returns the acid."},
                {"t": "steps", "items": [
                    {"h": r"<b>From ethanol to ethanoic acid:</b> oxidise ethanol with excess acidified $\ce{K2Cr2O7}$ under reflux: $\ce{CH3CH2OH + 2[O] -> CH3COOH + H2O}$. The orange dichromate turns green as $\ce{Cr2O7^2-}$ becomes $\ce{Cr^3+}$."},
                    {"h": r"<b>From ethanal to ethanoic acid:</b> mild oxidation with acidified $\ce{K2Cr2O7}$, or even with Tollens’ reagent (which is reduced to silver mirror)."},
                    {"h": r"<b>Industrial acetic acid:</b> methanol is carbonylated with carbon monoxide over a rhodium or iridium catalyst, $\ce{CH3OH + CO -> CH3COOH}$. Oxidation of acetaldehyde with air is the older route."},
                    {"h": r"<b>Formic acid:</b> carbon monoxide is heated with sodium hydroxide under pressure to give sodium formate, which is acidified: $\ce{CO + NaOH -> HCOONa}$ then $\ce{HCOONa + HCl -> HCOOH + NaCl}$. Formic acid is also obtained by hydrolysis of hydrogen cyanide."},
                    {"h": r"<b>Benzoic acid:</b> toluene is oxidised by hot alkaline $\ce{KMnO4}$ to sodium benzoate; acidification gives benzoic acid. Or a Grignard reagent, $\ce{C6H5MgBr}$, is treated with $\ce{CO2}$ followed by acid."},
                ]},
                {"t": "p", "h": r"<b>Physical properties.</b> Carboxylic acids of low molar mass are colourless liquids with a pungent smell; formic acid and acetic acid are completely miscible with water, while higher members are only slightly soluble because the hydrocarbon part grows. The boiling points of carboxylic acids are high for their molar mass because of the hydrogen-bonded dimer. Acetic acid freezes at 290 K; pure anhydrous acetic acid freezes on a cold day to a glassy solid and is called <b>glacial acetic acid</b>."},
                {"t": "key", "title": "Formic acid is a reducing agent", "h": r"Formic acid, $\ce{HCOOH}$, has a hydrogen attached to the carbonyl carbon, so it can be oxidised to carbon dioxide and water: $\ce{HCOOH -> CO2 + H2O}$. It therefore gives a <b>silver mirror with Tollens’ reagent</b> and decolourises acidified $\ce{KMnO4}$. Acetic acid has a methyl group in that position and is not oxidised in this way. This is why formic acid is both an acid and a reducing agent."},
                {"t": "warn", "title": "Common slip", "h": r"<b>$\ce{NaBH4}$ does not reduce carboxylic acids</b>; use $\ce{LiAlH4}$ to get the alcohol. And in the HVZ reaction the halogen enters the <b>α-position</b>, never the chain end — propanoic acid gives 2-bromopropanoic acid, not 3-bromopropanoic acid. Finally, soda lime decarboxylation removes the carboxyl carbon entirely: sodium acetate gives methane, not ethane."},
                {"t": "recall", "q": r"Starting from bromobenzene, how would you prepare benzoic acid in two steps? What type of reaction is the second step?", "a": r"Step 1: bromobenzene is converted to phenylmagnesium bromide, $\ce{C6H5MgBr}$, with magnesium in dry ether. Step 2: the Grignard reagent reacts with carbon dioxide to give the magnesium salt $\ce{C6H5COOMgBr}$, which is hydrolysed with dilute acid ($\ce{H3O+}$) to benzoic acid, $\ce{C6H5COOH}$. The second step is carbonation (addition of a Grignard reagent to a carbonyl-like carbon dioxide), followed by protonation."},
                {"t": "check", "q": r"Which of the following will NOT give a silver mirror when warmed with Tollens’ reagent?", "opts": [r"$\ce{HCOOH}$", r"$\ce{CH3CHO}$", r"$\ce{CH3COOH}$", r"$\ce{C6H5CHO}$"], "ans": 2, "why": r"Tollens’ reagent oxidises aldehydes and formic acid, which has an aldehydic hydrogen on its carboxyl carbon. Acetic acid, $\ce{CH3COOH}$, has a methyl group there and cannot be oxidised by the reagent; benzaldehyde is an aldehyde and gives a silver mirror."},
            ],
        },
    ],
    "recap": [
        {"term": "Carbonyl group", "text": r"Polar $\ce{C=O}$; carbon is sp², planar and $\delta+$. Aldehydes are more reactive than ketones (less steric hindrance, less +I electron release)."},
        {"term": "Preparation", "text": r"Oxidation of alcohols (PCC for aldehydes), ozonolysis of alkenes, hydration of alkynes ($\ce{Hg^2+/H+}$), Rosenmund reduction ($\ce{H2/Pd-BaSO4}$), Friedel–Crafts acylation."},
        {"term": "Nucleophilic addition", "text": r"$\ce{HCN}$ → cyanohydrin; $\ce{NaHSO3}$ → crystalline adduct (aldehydes and methyl ketones); Grignard → 1°/2°/3° alcohol; ammonia derivatives → oxime, hydrazone, 2,4-DNP derivative."},
        {"term": "Oxidation tests", "text": r"Tollens’ → silver mirror (aldehydes); Fehling’s → red $\ce{Cu2O}$ (aliphatic aldehydes only); iodoform test → yellow $\ce{CHI3}$ for $\ce{CH3CO-}$ or $\ce{CH3CH(OH)-}$."},
        {"term": "Aldol vs Cannizzaro", "text": r"With α-H and dilute NaOH → β-hydroxy carbonyl then α,β-unsaturated carbonyl; without α-H and concentrated NaOH → alcohol + carboxylate (disproportionation)."},
        {"term": "Carboxylic acids", "text": r"Acidic because the carboxylate ion is resonance-stabilised over two equivalent oxygens. −I groups increase acidity, +I groups decrease it; formic acid is a reducing acid."},
    ],
    "bank": {
        "mcq": [
            {"q": "Which of the following does not give a positive iodoform test?", "opts": ["Acetaldehyde", "Propan-2-ol", "Benzaldehyde", "Propanone"], "ans": 2, "why": r"The iodoform test needs a $\ce{CH3CO-}$ or $\ce{CH3CH(OH)-}$ group. Benzaldehyde, $\ce{C6H5CHO}$, has neither; its α-carbon is an aromatic ring carbon with no hydrogen. Acetaldehyde, propan-2-ol and propanone all contain the required methyl unit."},
            {"q": r"The product formed when benzoyl chloride reacts with dimethylcadmium is:", "opts": ["Benzaldehyde", "Acetophenone", "Benzophenone", "Toluene"], "ans": 1, "why": r"$\ce{2C6H5COCl + (CH3)2Cd -> 2C6H5COCH3 + CdCl2}$. The organocadmium reagent supplies a methyl group to the acyl carbon to give acetophenone (1-phenylethanone). A second methyl group is not introduced because the ketone product is less reactive than the acid chloride."},
            {"q": "Acid chlorides are reduced to aldehydes by hydrogen in the presence of:", "opts": ["Pd–BaSO4 (partially poisoned)", "LiAlH4 in dry ether", "NaBH4 in methanol", "Zn–Hg and concentrated HCl"], "ans": 0, "why": r"This is the Rosenmund reduction. The palladium catalyst is poisoned with barium sulphate (and usually small amounts of sulphur or quinoline) so that the aldehyde is not reduced further to an alcohol. LiAlH4 gives an alcohol; Zn–Hg/HCl removes the oxygen altogether."},
            {"q": r"Which of the following undergoes a Cannizzaro reaction with concentrated NaOH?", "opts": ["Acetaldehyde", "Propanal", "Propanone", "Benzaldehyde"], "ans": 3, "why": r"Cannizzaro reaction occurs only for aldehydes without α-hydrogens. Benzaldehyde has no α-H, so it disproportionates to benzyl alcohol and sodium benzoate. Acetaldehyde, propanal and propanone all have α-H and undergo aldol-type reactions instead."},
            {"q": "Which of the following gives a positive Fehling’s test?", "opts": ["Benzaldehyde", "Propanone", "Propanal", "Phenol"], "ans": 2, "why": r"Fehling’s solution is reduced by aliphatic aldehydes such as propanal, giving a red precipitate of $\ce{Cu2O}$. Benzaldehyde (aromatic aldehyde) does not reduce Fehling’s solution, propanone is a ketone, and phenol is not an aldehyde."},
        ],
        "ar": [
            {"assertion": "Benzaldehyde is less reactive than ethanal towards nucleophilic addition.", "reason": "The benzene ring in benzaldehyde withdraws electron density from the carbonyl carbon by resonance, making it more positive.", "ans": 2, "why": r"The assertion is true, but the reason is false. The benzene ring <em>donates</em> electron density to the carbonyl carbon by resonance (+R), reducing its positive charge; the ring also adds steric bulk. Both effects make benzaldehyde less reactive than ethanal."},
            {"assertion": "Aldehydes and ketones containing α-hydrogens undergo aldol condensation in the presence of dilute NaOH.", "reason": "Dilute alkali removes an α-hydrogen to form a resonance-stabilised enolate, which attacks the carbonyl carbon of another molecule.", "ans": 0, "why": "Both statements are true and the reason correctly explains the assertion. The enolate is the nucleophile; the product is a β-hydroxy aldehyde or ketone, which dehydrates on heating."},
        ],
        "vsa": [
            {"q": "Why is the boiling point of a carboxylic acid higher than that of an aldehyde or an alcohol of comparable molar mass?", "a": r"Two carboxylic acid molecules associate through two hydrogen bonds to form a cyclic dimer, $\ce{(RCOOH)2}$. Breaking these strong intermolecular hydrogen bonds requires more energy. An alcohol has only one $\ce{O-H}$ group per molecule and cannot form a doubly hydrogen-bonded dimer, so its boiling point is lower (ethanoic acid, 391 K; ethanol, 351 K)."},
            {"q": "Give one chemical test to distinguish between propanal and propanone.", "a": r"<b>Tollens’ test:</b> warm each with ammoniacal silver nitrate. Propanal, an aldehyde, gives a silver mirror; propanone gives no mirror. <b>Iodoform test:</b> propanone has a $\ce{CH3CO-}$ group and gives a yellow precipitate of $\ce{CHI3}$ with iodine and NaOH; propanal has no $\ce{CH3CO-}$ group and does not give the test."},
            {"q": "What happens when sodium acetate is heated with soda lime? Name the process and write the equation.", "a": r"Decarboxylation occurs: the carboxylate loses carbon dioxide as the sodium salt reacts with soda lime, giving methane and sodium carbonate. $\ce{CH3COONa + NaOH -> CH4 + Na2CO3}$. This is the laboratory preparation of methane."},
        ],
        "sa": [
            {"q": "How will you distinguish between acetaldehyde and benzaldehyde using chemical tests? Give the reagents and observations.", "a": r"Both are aldehydes and both reduce Tollens’ reagent, giving a silver mirror. The difference lies elsewhere. <b>Fehling’s test:</b> acetaldehyde gives a red precipitate of $\ce{Cu2O}$ on heating with Fehling’s solution; benzaldehyde gives no red precipitate. <b>Iodoform test:</b> acetaldehyde has a $\ce{CH3CO-}$ group and gives a yellow precipitate of $\ce{CHI3}$ with $\ce{I2/NaOH}$; benzaldehyde does not. <b>With concentrated NaOH:</b> benzaldehyde undergoes the Cannizzaro reaction (benzyl alcohol + sodium benzoate), because it has no α-hydrogen; acetaldehyde has α-hydrogens and does not undergo Cannizzaro reaction."},
            {"q": r"An organic compound A with molecular formula $\ce{C3H6O}$ gives a yellow precipitate with iodine and NaOH but does not reduce Tollens’ reagent. Identify A. Write the equation for its iodoform reaction. What is the product when A is reduced with $\ce{NaBH4}$?", "a": r"A is propanone (acetone), $\ce{CH3COCH3}$. It has a $\ce{CH3CO-}$ group (iodoform positive) but is a ketone (Tollens’ negative). Iodoform reaction: $\ce{CH3COCH3 + 3I2 + 4NaOH -> CHI3 + CH3COONa + 3NaI + 3H2O}$. Reduction with $\ce{NaBH4}$ gives propan-2-ol, $\ce{CH3CH(OH)CH3}$."},
            {"q": "Account for the following: (i) Chloroacetic acid is stronger than acetic acid. (ii) Formic acid gives a silver mirror with Tollens’ reagent. (iii) Carboxylic acids have higher boiling points than alcohols of comparable molar mass.", "a": r"(i) Chlorine withdraws electron density through the σ bonds by the −I effect, dispersing the negative charge of the carboxylate ion and stabilising it. Methyl in acetic acid releases electrons (+I) and destabilises the anion, so chloroacetic acid (pK<sub>a</sub> 2.86) is stronger than acetic acid (pK<sub>a</sub> 4.76). (ii) Formic acid, $\ce{HCOOH}$, has an aldehydic hydrogen attached to the carbonyl carbon, so Tollens’ reagent oxidises it to $\ce{CO2}$ and water while $\ce{Ag+}$ is reduced to metallic silver. (iii) Carboxylic acids form hydrogen-bonded cyclic dimers, whereas alcohols form only single hydrogen-bonded chains; the dimeric association raises the boiling point."},
        ],
        "la": [
            {"q": r"(a) Explain why aldehydes are more reactive than ketones towards nucleophilic addition. (b) Why are aromatic aldehydes less reactive than aliphatic aldehydes? (c) Write the steps of the base-catalysed aldol condensation of ethanal and name the product formed before and after dehydration.", "a": r"(a) Aldehydes are more reactive for two reasons. Sterically, only one carbon group is attached to the carbonyl carbon, so the nucleophile can approach easily; a ketone has two bulky groups shielding the carbon. Electronically, the two alkyl groups in a ketone release electron density by the +I effect, reducing the positive charge on the carbonyl carbon; an aldehyde has at most one such group. (b) In benzaldehyde the benzene ring donates electron density to the carbonyl carbon by resonance (+R), lowering the δ+ charge, and the ring is bulky. Hence benzaldehyde is less reactive than ethanal. (c) Dilute NaOH removes an α-hydrogen from one molecule of ethanal to give the resonance-stabilised enolate $\ce{CH2=CH-O- <-> -CH2-CH=O}$. The α-carbon of the enolate attacks the carbonyl carbon of a second ethanal molecule. Protonation of the resulting alkoxide gives 3-hydroxybutanal (aldol, $\ce{CH3CH(OH)CH2CHO}$). On heating it loses a molecule of water to give but-2-enal, $\ce{CH3CH=CHCHO}$, an α,β-unsaturated aldehyde."},
            {"q": r"(a) How are carboxylic acids prepared from (i) a primary alcohol, (ii) a nitrile, (iii) a Grignard reagent? Write balanced equations. (b) An acid X on heating with soda lime gives methane. X reacts with chlorine in the presence of red phosphorus to give Y, which on hydrolysis with dilute KOH gives 2-hydroxyacetic acid. Identify X and Y and write the equations.", "a": r"(a) (i) Oxidation of a primary alcohol with excess acidified $\ce{K2Cr2O7}$ or $\ce{KMnO4}$: $\ce{CH3CH2OH + 2[O] -> CH3COOH + H2O}$. (ii) Hydrolysis of a nitrile prepared from an alkyl halide and $\ce{KCN}$: $\ce{CH3CN + 2H2O + H+ -> CH3COOH + NH4+}$ (the acid is released on acidification of the amide/acid salt). (iii) A Grignard reagent adds to carbon dioxide and the salt is hydrolysed: $\ce{C6H5MgBr + CO2 -> C6H5COOMgBr}$, then $\ce{C6H5COOMgBr + H3O+ -> C6H5COOH + Mg(OH)Br}$. (b) X is acetic acid, $\ce{CH3COOH}$: its sodium salt with soda lime gives methane. With $\ce{Cl2/red P}$ it undergoes the HVZ reaction to give chloroacetic acid, $\ce{ClCH2COOH}$ (Y). Hydrolysis of Y with dilute KOH replaces chlorine by hydroxyl: $\ce{ClCH2COOH + KOH -> HOCH2COOH + KCl}$ (acidified to give glycollic acid, 2-hydroxyacetic acid)."},
        ],
        "cb": [
            {"title": "Benzaldehyde and the Cannizzaro reaction", "intro": r"Aromatic compound A has the molecular formula $\ce{C7H6O}$. It gives a silver mirror with Tollens’ reagent but no red precipitate with Fehling’s solution. With concentrated NaOH, A gives two organic products B and C; C is the sodium salt of a carboxylic acid. With hydroxylamine, A gives D; with methylmagnesium bromide followed by hydrolysis, A gives E.", "parts": [
                {"q": "Identify A and write the equation for its reaction with Tollens’ reagent.", "a": r"A is benzaldehyde, $\ce{C6H5CHO}$. $\ce{C6H5CHO + 2[Ag(NH3)2]+ + 3OH- -> C6H5COO- + 2Ag + 4NH3 + 2H2O}$. The silver mirror confirms the aldehyde group; the absence of a red precipitate with Fehling’s solution is characteristic of an aromatic aldehyde.", "m": 1},
                {"q": "Identify B and C and explain why A undergoes the Cannizzaro reaction while ethanal does not.", "a": r"B is benzyl alcohol, $\ce{C6H5CH2OH}$, and C is sodium benzoate, $\ce{C6H5COONa}$: $\ce{2C6H5CHO + NaOH -> C6H5CH2OH + C6H5COONa}$. Benzaldehyde has no α-hydrogen, so dilute alkali cannot form an enolate and aldol condensation is impossible. In concentrated NaOH, one molecule is reduced to the alcohol and another is oxidised to the carboxylate. Ethanal has α-hydrogens, so it forms an enolate and undergoes aldol condensation instead.", "m": 2},
                {"q": "Identify D and E and write the two reactions.", "a": r"D is benzaldehyde oxime, $\ce{C6H5CH=NOH}$: $\ce{C6H5CHO + NH2OH -> C6H5CH=NOH + H2O}$. E is 1-phenylethanol, $\ce{C6H5CH(OH)CH3}$: $\ce{C6H5CHO + CH3MgBr -> C6H5CH(OMgBr)CH3}$, which on acid hydrolysis gives $\ce{C6H5CH(OH)CH3}$. The Grignard carbon adds to the carbonyl carbon to give a secondary alcohol.", "m": 2},
            ]},
        ],
    },
}


from content.chapters.deep.c08 import EXTRA as _AUTO_EXTRA

CHAPTER["sections"].extend(_AUTO_EXTRA)
