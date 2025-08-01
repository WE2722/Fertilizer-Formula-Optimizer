# incompatibility_rules.py

INCOMPATIBILITY_RULES = {
    # --- RÈGLES EXISTANTES MISES À JOUR ET FUSIONNÉES ---
    frozenset({"Urea", "Ammonium Nitrate"}): {
        "status": "incompatible",
        "conditions": "Do not blend. Mixing forms a wet slurry and rapidly degrades (requires immediate use or neutralization).",
        "chemical": "Reacts via urea hydrolysis: ammonia and carbon dioxide are released, producing ammonium carbonate and nitric acid. Moisture triggers dissolution and recrystallization between NH₃, H₂O, CO₂ and NO₃⁻.",
        "physical": "Blend becomes very hygroscopic and sticky, quickly absorbing water to form a sludge. High risk of caking and segregation under humidity.",
        "storage": "Unstable – cannot be stored as a mixture. Even slight moisture leads to decomposition and liquefaction of the blend.",
        "safety": "High risk: mixtures can be explosive (AN/urea can detonate) and generate heat. Explosion/detonation hazard due to ammonium nitrate content."
    },
    frozenset({"Ammonium Sulphate", "Urea"}): {
        "status": "compatible",
        "conditions": "Blend only when dry; store sealed. Avoid humidity to prevent caking (both are hygroscopic).",
        "chemical": "No adverse chemical reaction in dry blend. If moisture is present, a mild acid-base reaction can form ammonium bisulfate, but normally stable.",
        "physical": "Both components are hygroscopic; blend can cake or cake over time. Particle sizes are similar (granular AS matches urea).",
        "storage": "Stable if kept dry. Over time moisture will be absorbed, reducing blend quality (apply anti-caking if needed).",
        "safety": "No major hazards. Watch for dust and modest acidity. Compatibility with ammonium nitrate issues (e.g. detonation) does not apply since only AS here."
    },
    frozenset({"Mono‑ammonium Phosphate", "Urea"}): {
        "status": "limited", # Changé de compatible à limited basé sur la nouvelle description
        "conditions": "Blend with care: ensure low humidity during mixing and storage to minimize ammonia loss.",
        "chemical": "In dry mix, minimal reaction. If moisture is present, can form sticky urea phosphate (see polymeric condensation).",
        "physical": "Both absorb moisture (MAP especially). Risk of stickiness/caking (urea phosphate glue) upon damp conditions.",
        "storage": "Should be used promptly or stored airtight. Over time, moisture may induce fusion (urea phosphate crystals) and lumping.",
        "safety": "No serious hazard. Monitor humidity to avoid NH₃ off-gassing (free acid in MAP can hydrolyze urea releasing ammonia)."
    },
    frozenset({"Di‑ammonium Phosphate", "Urea"}): {
        "status": "limited", # Changé de compatible à limited basé sur la nouvelle description
        "conditions": "Dry-mix and promptly apply; keep humidity low to avoid reaction.",
        "chemical": "Similar to MAP case: in presence of moisture, can form sticky ammonium phosphate salts with urea as part of structure.",
        "physical": "DAP is less hygroscopic than MAP, but blend still cakes if damp. Particles mesh well dry.",
        "storage": "Stable if dry; if any moisture, surface dissolution causes gluey bridges (capillary caking).",
        "safety": "No unusual hazards. (Monitor for ammonia release if blend gets wet.)"
    },
    frozenset({"Single Superphosphate", "Urea"}): {
        "status": "incompatible",
        "conditions": "Do not blend. Even in dry form, SSP contains free acid and moisture which triggers immediate reaction with urea.",
        "chemical": "PH₂PO₄⁻ in SSP with urea forms ammonium salts and ammonium sulfate; hydrolysis of urea to NH₄⁺, CO₂ occurs quickly.",
        "physical": "Blend quickly becomes moist/sticky as urea and SSP neutralize (often observed as a wet cake). Particles bond and cake severely.",
        "storage": "Unstable: should not be stored. High moisture absorption leads to a hard, unusable clump.",
        "safety": "Low hazard beyond caking. (No fire risk, but gas venting possible; free acid means exotherm and NH₃ release.)"
    },
    frozenset({"Triple Superphosphate", "Urea"}): {
        "status": "incompatible",
        "conditions": "Avoid mixing. Even small humidity causes reaction.",
        "chemical": "Like SSP: high P₂O₅ acid content causes urea to hydrolyze, releasing ammonia and carbon dioxide.",
        "physical": "Blend immediately becomes sticky and caked (see SSP). Excess heat and moisture lead to severe clumping.",
        "storage": "Not recommended; any stored mix will cake and lose efficacy.",
        "safety": "Safe in terms of fire/explosion, but blend must not be stored due to gas evolution."
    },
    frozenset({"Ammonium Nitrate", "Ammonium Sulphate"}): {
        "status": "limited",
        "conditions": "Mix dry; blend should be used fresh. Avoid long storage, especially in warm conditions.",
        "chemical": "AN + AS can react to form ammonium sulfamate and nitrate, releasing heat. Free acid or organics greatly increase detonation risk.",
        "physical": "Both are hygroscopic; blend may become damp. Typically forms a semi-solid if moisture present.",
        "storage": "Very risky: AN/AS is a known explosive mixture. Store only if absolutely dry and for minimal time.",
        "safety": "Extremely hazardous: detonation risk and corrosive acids. Legally regulated to prevent amateur mixing."
    },
    frozenset({"Ammonium Nitrate", "Mono-ammonium Phosphate"}): {
        "status": "limited",
        "conditions": "Dry mix only. Keep away from moisture to prevent neutralization.",
        "chemical": "NH₄NO₃ + NH₄H₂PO₄ yields a neutral blend with no violent reaction. However free acids (in MAP) can slowly decompose AN if present.",
        "physical": "Blend is granular; segregates little. Can cake if any water (MAP is somewhat acidic/hygroscopic).",
        "storage": "Store sealed. High free acid in MAP reduces AN stability over time (slow decomposition).",
        "safety": "Moderate: AN explosion risk remains. MAP has slight acidity but no combustible parts; main risk is AN detonation if contaminated."
    },
    frozenset({"Ammonium Nitrate", "Single Superphosphate"}): {
        "status": "limited",
        "conditions": "Only blend when completely dry, and avoid storage. Use immediately after mixing.",
        "chemical": "H₂SO₄ and H₃PO₄ in SSP can slowly decompose AN; mixture forms acidic ammonium phosphates and sulfates, releasing heat.",
        "physical": "Absorbs moisture strongly and cakes to a solid mass. SSP moisture must be low for any mix.",
        "storage": "Very unstable. Expect immediate clumping; cannot store a cohesive product.",
        "safety": "Moderate hazard: SSP itself is not explosive, but AN component still poses risk. Acid content could corrode containers or cause local hot spots."
    },
    frozenset({"Ammonium Nitrate", "Di-ammonium Phosphate"}): {
        "status": "compatible",
        "conditions": "Blend should be dry and used soon. Monitor moisture content in DAP (some acidity present).",
        "chemical": "No immediate dangerous reaction; both contain ammonium so pH is near neutral. AN decomposition slow if free acid is present.",
        "physical": "DAP is granular like AN. Blend flows well but will cake if humid.",
        "storage": "Relatively stable; dryness important. Ensure anti-caking additives if storing.",
        "safety": "AN hazards remain but DAP brings no flammables. Basic nitrates combination – treat as AN storage."
    },
    frozenset({"Di-ammonium Phosphate", "Single Superphosphate"}): {
        "status": "limited", # Not fully incompatible, but limited
        "conditions": "Handle dry; avoid moisture and pressurization.",
        "chemical": "DAP is alkaline, SSP is acidic. They neutralize each other partially, releasing heat and moisture. Can form complex calcium-ammonium phosphates.",
        "physical": "Blend will tend to cake as moisture is drawn from ambient to neutralize acids. SSP moisture is critical.",
        "storage": "Not stable. Even minor humidity cements granules into hard lumps.",
        "safety": "Low hazard, but blend solidifies dangerously (risk of collapse)."
    },

    # --- NOUVELLES RÈGLES AJOUTÉES ---
    frozenset({"Urea", "Calcium Ammonium Nitrate"}): {
        "status": "incompatible",
        "conditions": "Not recommended to blend. The mixture will also attract moisture and degrade rapidly.",
        "chemical": "Similar to AN: urea hydrolyzes with CAN’s nitrate, releasing ammonia and carbon dioxide, forming ammonium carbonate and calcium nitrate byproducts.",
        "physical": "Blend becomes hygroscopic and sludgy; particles will clump and cake easily.",
        "storage": "Unstable if mixed; avoid storage – use components separately.",
        "safety": "Dangerous: CAN contains ammonium nitrate, so blending with urea poses detonation risk and potential gas release."
    },
    frozenset({"Urea", "Calcium nitrate"}): { # Assuming "Calcium nitrate" refers to a generic material
        "status": "limited",
        "conditions": "Mix in dry conditions with immediate use; avoid high humidity. Blend should be used fresh as calcium nitrate is hygroscopic.",
        "chemical": "No strong reaction in dry mix, but with moisture Ca²⁺ and urea can form ammonium carbamate or nitrate complexes at interfaces.",
        "physical": "Calcium nitrate is very hygroscopic (low critical humidity), so the mix can cake and soften if humid.",
        "storage": "Moderately stable if kept very dry and cool. Monitor for any gypsum precipitation when moisture is present.",
        "safety": "Calcium nitrate is not explosive, but blend can crust and segregate if humid. No significant toxic hazard beyond normal fertilizer dust."
    },
    frozenset({"Urea", "Potassium Chloride"}): {
        "status": "compatible",
        "conditions": "Good blend under normal conditions. Avoid moisture to prevent common caking.",
        "chemical": "No significant chemical reaction; urea and KCl are neutral salts in dry form.",
        "physical": "Particle sizes of urea and MOP are well matched. Both have moderate hygroscopicity, so avoid high humidity.",
        "storage": "Blend is stable if dry. Urea’s endothermic dissolution / moisture sensitivity is main concern (keep moisture out).",
        "safety": "Safe blend. (KCl is non-reactive; no explosion or toxicity beyond fertilizer norms.)"
    },
    frozenset({"Urea", "Potassium Sulphate"}): {
        "status": "compatible",
        "conditions": "Mix only when dry, and use or bag immediately to avoid humidity.",
        "chemical": "No chemical incompatibility. Both are neutral salts; dryness ensures stability.",
        "physical": "Potassium sulfate is slightly hygroscopic but less so than KCl. Blend may cake over time if moist.",
        "storage": "Reasonably stable dry, but control storage humidity to prevent caking (monitor CRH, use anti-caking if needed).",
        "safety": "Safe. (K₂SO₄ is inert; no risk of fire or explosion with urea.)"
    },
    frozenset({"Urea", "Calcium Carbonate"}): { # Mapping "Limestone/dolomite"
        "status": "limited",
        "conditions": "Blend dry; exposure to CO₂ or acid is risky. Use immediately after blending.",
        "chemical": "Urea can be hydrolyzed by carbonates in presence of moisture (forming NH₃ and CO₂). Reaction is slow but exothermic.",
        "physical": "Crystalline CaCO₃ is inert solid; blend stays free-flowing dry. If any moisture, ammonia gas may evolve under formation of ammonium carbonate.",
        "storage": "Poor: urea + lime can generate heat/CO₂ over time if moist. Store separately or very dry.",
        "safety": "Watch for ammonia gas venting and dust. Not explosive, but heat release from neutralization can occur."
    },
     frozenset({"Urea", "Compacted Dolomite"}): { # Mapping "Limestone/dolomite"
        "status": "limited",
        "conditions": "Blend dry; exposure to CO₂ or acid is risky. Use immediately after blending.",
        "chemical": "Urea can be hydrolyzed by carbonates in presence of moisture (forming NH₃ and CO₂). Reaction is slow but exothermic.",
        "physical": "Crystalline CaCO₃ is inert solid; blend stays free-flowing dry. If any moisture, ammonia gas may evolve under formation of ammonium carbonate.",
        "storage": "Poor: urea + lime can generate heat/CO₂ over time if moist. Store separately or very dry.",
        "safety": "Watch for ammonia gas venting and dust. Not explosive, but heat release from neutralization can occur."
    },
    frozenset({"Ammonium Nitrate", "Calcium Ammonium Nitrate"}): {
        "status": "limited",
        "conditions": "Blend in dry conditions only. Avoid moisture and heat; use anti-caking if stored.",
        "chemical": "Both contain NH₄NO₃. Mixture raises risk of accelerated self-heating or detonation due to close contact of nitrate salts.",
        "physical": "Similar salts minimize segregation. However, hygroscopic nitrates may cake; keep humidity very low.",
        "storage": "Unstable if moist. Even dry blends can undergo exothermic decomposition over time; stabilized coatings (CAN) help but risk remains.",
        "safety": "High risk: AN mixtures are detonation-sensitive. Safety requires following strict regulations."
    },
    frozenset({"Ammonium Nitrate", "Calcium nitrate"}): { # Generic Calcium Nitrate
        "status": "limited",
        "conditions": "Blend when extremely dry; minimize humidity. Use immediately.",
        "chemical": "No strong direct reaction beyond combining nitrates. However, AN’s urea content (if any) and Ca²⁺ might form nitrates or carbonates with moisture.",
        "physical": "Low segregation (both are soluble salts) but hygroscopic – will cake in moist air. Surfaces must be dry.",
        "storage": "Moisture-sensitive: store dry. AN retains detonability; mixing with Ca-nitrate does not neutralize that risk.",
        "safety": "Moderate risk: still an AN-based blend. Keep away from heat and contaminants (like sulfur)."
    },
    frozenset({"Ammonium Nitrate", "Potassium Nitrate"}): { # Generic Potassium Nitrate
        "status": "limited",
        "conditions": "Dry blend only. Ensure no sulfur contact (ignition risk). Low humidity storage.",
        "chemical": "Mixture of nitrates; high oxidizer content. Potassium nitrate and AN together increase oxygen potential.",
        "physical": "Both salts are soluble; blend can cake if damp. Can form a homogeneous solid when dry.",
        "storage": "Unstable if wet. Dry blend still detonation-sensitive like AN alone; minor spike risk.",
        "safety": "Hazardous: strong oxidizer combination can fuel fire/explosion if contaminated (avoid fuel sources, sulfur)."
    },
    frozenset({"Ammonium Nitrate", "Potassium Chloride"}): {
        "status": "compatible",
        "conditions": "Blend when dry; apply promptly. Avoid moisture ingress.",
        "chemical": "No acid-base reaction. KCl is neutral; AN provides nitrates.",
        "physical": "Similar crystal size possible; KCl slightly hygroscopic. Blend may cake if humid but is manageable.",
        "storage": "Generally stable if dry. Keep AN grade stabilized (e.g. with oil coating) to reduce caking.",
        "safety": "Relatively safe if kept dry. KCl does not add hazard. (However, as pure AN mix, must follow AN safety protocols.)"
    },
    frozenset({"Ammonium Nitrate", "Potassium Sulphate"}): {
        "status": "limited",
        "conditions": "Blend dry; very low humidity. Keep sulfur away until application (combustion hazard).",
        "chemical": "AN is a strong oxidizer and K₂SO₄ is neutral, but K₂SO₄ contact with AN can catalyze decomposition; ammonia can react with sulfate to some extent.",
        "physical": "K₂SO₄ and AN are different particle sizes (segregation possible); both hygroscopic, blend prone to caking.",
        "storage": "Risky if moist. Dry storage safer, but standard AN care (stabilizer, no contamination) still needed.",
        "safety": "Exercise caution: AN + sulfates can accelerate decomposition. Sulfur (though locked in sulfate) and nitrate can react – keep mix dry."
    },
    frozenset({"Ammonium Nitrate", "Calcium Carbonate"}): { # Mapping "Limestone/dolomite"
        "status": "limited",
        "conditions": "Blend dry, slowly. Avoid any free acids (even CO₂) – limestone can release CO₂ that affects AN stability.",
        "chemical": "CO₃²⁻ has no strong effect on AN without water, but moisture can carbonatize ammonium to ammonium bicarbonate, which decomposes.",
        "physical": "Fine CaCO₃ particles with AN crystals. Good flow if dry; can cake if humid (carbonate can absorb CO₂ moisture).",
        "storage": "Not ideal: moisture and CO₂ may reduce AN’s thermal stability (warns on carbonates with free acid).",
        "safety": "Keep ventilated: limestone is inert but dust may irritate. AN still an oxidizer – watch for decomposition heat if water present."
    },
    frozenset({"Ammonium Nitrate", "Compacted Dolomite"}): { # Mapping "Limestone/dolomite"
        "status": "limited",
        "conditions": "Blend dry, slowly. Avoid any free acids (even CO₂) – limestone can release CO₂ that affects AN stability.",
        "chemical": "CO₃²⁻ has no strong effect on AN without water, but moisture can carbonatize ammonium to ammonium bicarbonate, which decomposes.",
        "physical": "Fine CaCO₃ particles with AN crystals. Good flow if dry; can cake if humid (carbonate can absorb CO₂ moisture).",
        "storage": "Not ideal: moisture and CO₂ may reduce AN’s thermal stability (warns on carbonates with free acid).",
        "safety": "Keep ventilated: limestone is inert but dust may irritate. AN still an oxidizer – watch for decomposition heat if water present."
    },
    frozenset({"Calcium Ammonium Nitrate", "Calcium nitrate"}): {
        "status": "compatible",
        "conditions": "Blend dry and use promptly. Store only if very dry to prevent moisture uptake.",
        "chemical": "No reactive chemistry: both are basic nitrates with Ca²⁺. They dilute each other’s nitrate content.",
        "physical": "Both are coarse, granular nitrate salts. Good flow; both are hygroscopic though (AN stabilized form helps).",
        "storage": "Fairly stable if dry. Risk: moisture can form small amounts of CaCO₃ precipitate (gypsum not relevant here).",
        "safety": "Low hazard beyond normal nitrate precaution. No strong reducing agents present."
    },
    frozenset({"Calcium Ammonium Nitrate", "Ammonium Sulphate"}): {
        "status": "limited",
        "conditions": "Mix dry; avoid high humidity. Use soon.",
        "chemical": "CAN plus (NH₄)₂SO₄ yields a complex of ammonium nitrate and sulfate. AN decomposition hazards persist.",
        "physical": "Segregation risk low (similar SGN). Tendency to cake moderate (sulfate and nitrate are hygroscopic).",
        "storage": "Not highly stable: moisture uptake can release heat (detonability). Use anti-caking agents.",
        "safety": "Caution: contains AN, so detonation hazard exists. AS adds moisture risk. Regulatory limits apply."
    },
    frozenset({"Calcium Ammonium Nitrate", "Potassium Nitrate"}): {
        "status": "compatible",
        "conditions": "Dry mixing only; minimize humidity.",
        "chemical": "Mixture of CAN and KNO₃ – primarily nitrates with Ca and K. No acid or fuel, just strong oxidizers.",
        "physical": "Particles should mix uniformly; both salts are similar size in granular grade. Hygroscopicity moderate.",
        "storage": "Stable if kept dry; risk of softening/caking if damp.",
        "safety": "Treat as AN blend: no fuels present but very oxidizing. Keep away from organics."
    },
    frozenset({"Calcium Ammonium Nitrate", "Potassium Chloride"}): {
        "status": "compatible",
        "conditions": "Dry blend; humidity control.",
        "chemical": "No reactive chemistry (KCl is neutral salt). Mixing does not produce precipitate.",
        "physical": "Good mixing: KCl prills and CAN granules blend well. Monitor moisture (KCl is somewhat deliquescent).",
        "storage": "Blend stable when dry. Over time, moisture ingress can cause particle softening.",
        "safety": "Safe (similar to KCl + AN scenario): no special hazard, aside from normal dust and slight chloride corrosion."
    },
    frozenset({"Calcium Ammonium Nitrate", "Potassium Sulphate"}): {
        "status": "compatible",
        "conditions": "Blend in low-humidity environment.",
        "chemical": "Primarily potassium and calcium nitrates/sulfates. No incompatibility; both are neutral to mildly basic.",
        "physical": "Potential segregation (K₂SO₄ often finer), but generally good mix. Hygroscopicity modest (CAN is stabilized, K₂SO₄ low).",
        "storage": "Stable if dry. Calcium presence may form minor gypsum if moisture and sulfate both present, but usually minor.",
        "safety": "Standard fertilizer mix. (No organic fuel, no free acid; minimal hazard.)"
    },
    frozenset({"Calcium Ammonium Nitrate", "Mono-ammonium Phosphate"}): {
        "status": "compatible",
        "conditions": "Dry-blend only; ensure MAP is low-moisture. Keep alkalinity in mind (MAP is acidic).",
        "chemical": "Map’s acid will partly neutralize CAN’s nitrate; no violent reaction. Some ammonium nitrate may form from NH₃ transfer.",
        "physical": "Granular MAP and CAN mix well. If any moisture, can form a slurry or caking at interface (due to neutralization).",
        "storage": "Use relatively soon. Moisture leads to N loss as NH₃, and possible caking.",
        "safety": "Low hazard. Minimal nitrate/sulfate oxidation risk; main concern is dust."
    },
    frozenset({"Calcium Ammonium Nitrate", "Di-ammonium Phosphate"}): {
        "status": "compatible",
        "conditions": "Blend in dry conditions. Store sealed.",
        "chemical": "Weak acid-base: DAP can partially neutralize CAN; mixture mostly inert salts.",
        "physical": "Blend flows well (grains are similar). Hygroscopicity moderate; avoid dampness to prevent lumping.",
        "storage": "Stable if dry; if moist, check for caking or small heat release from ammonium sulfate formation.",
        "safety": "General fertilizer safety; no detonable fuel. Maintain stable AN grade of CAN to avoid issues."
    },
    frozenset({"Calcium Ammonium Nitrate", "Single Superphosphate"}): {
        "status": "limited",
        "conditions": "Dry blending only; handle quickly. SSP must be very dry.",
        "chemical": "SSP contains sulfuric and phosphoric acids that slowly decompose AN; mixture yields ammonium sulfates and phosphates.",
        "physical": "Absorbs moisture strongly – blend will cake into a paste if any humidity. Must minimize moisture to avoid hard agglomerates.",
        "storage": "Not stable. Immediate caking and slow heat release make long-term storage impossible.",
        "safety": "AN risks persist; added acids are corrosive. Danger: if even small water present, violent reactions can occur."
    },
    frozenset({"Calcium Ammonium Nitrate", "Calcium Carbonate"}): { # "Limestone/dolomite"
        "status": "compatible",
        "conditions": "Blend dry, then apply. Avoid CO₂ and moisture.",
        "chemical": "Limestone will neutralize any free acid in CAN (if present) forming calcium nitrate and CO₂; otherwise inert.",
        "physical": "Solid CaCO₃ mixes with granules without issue. Potential dust hazard.",
        "storage": "Stable; CaCO₃ is non-hygroscopic. Ensure CAN stabilization remains effective (humidity can still trigger AN issues).",
        "safety": "Safe from chemical reaction standpoint. (Watch for dust; AN component still requires general AN storage care.)"
    },
    frozenset({"Calcium Ammonium Nitrate", "Compacted Dolomite"}): { # "Limestone/dolomite"
        "status": "compatible",
        "conditions": "Blend dry, then apply. Avoid CO₂ and moisture.",
        "chemical": "Limestone will neutralize any free acid in CAN (if present) forming calcium nitrate and CO₂; otherwise inert.",
        "physical": "Solid CaCO₃ mixes with granules without issue. Potential dust hazard.",
        "storage": "Stable; CaCO₃ is non-hygroscopic. Ensure CAN stabilization remains effective (humidity can still trigger AN issues).",
        "safety": "Safe from chemical reaction standpoint. (Watch for dust; AN component still requires general AN storage care.)"
    },
    frozenset({"Calcium nitrate", "Ammonium Sulphate"}): {
        "status": "compatible",
        "conditions": "Mix dry. Limit moisture exposure to prevent secondary reactions.",
        "chemical": "Simple mix of calcium and ammonium salts: no new compounds in dry state.",
        "physical": "Calcium nitrate is deliquescent; blend will become wet. Use anti-caking agents.",
        "storage": "Unstable in humidity: forms solution (gypsum may precipitate if dry out). Dry blends ok temporarily.",
        "safety": "Non-explosive, but risk of gypsum precipitation (CaSO₄) if stored wet. Segregation of fines possible."
    },
    frozenset({"Calcium nitrate", "Potassium Nitrate"}): {
        "status": "compatible",
        "conditions": "Dry blend, then use quickly. Store dry.",
        "chemical": "Inert mix of nitrates (Ca and K). All components are water-soluble salts.",
        "physical": "Good physical compatibility (similar salts). Both very hygroscopic; blend cements hard if wet.",
        "storage": "Handle like AN: avoid moisture. Even slight wetting will yield a liquid solution.",
        "safety": "No fuel present, so no explosion risk. Still an oxidizer mix – keep away from reducing agents."
    },
    frozenset({"Calcium nitrate", "Potassium Chloride"}): {
        "status": "compatible",
        "conditions": "Blend while dry; no special precautions besides dryness.",
        "chemical": "No reactive chemistry (CaNO₃, KCl).",
        "physical": "Blend flows well; moderate hygroscopicity from CaNO₃. KCl has low deliquescence threshold.",
        "storage": "Stable if dry, but tends to cake in humidity (especially CaNO₃).",
        "safety": "Low hazard. (Calcium nitrate is a strong oxidizer; as long as it's dry and away from organics, it's safe.)"
    },
    frozenset({"Calcium nitrate", "Potassium Sulphate"}): {
        "status": "compatible",
        "conditions": "Dry blending; use promptly.",
        "chemical": "Mostly inert. Calcium can form gypsum with K₂SO₄ if water is introduced (Ca²⁺ + SO₄²⁻).",
        "physical": "Gypsum formation is primary concern. Dry, blend is coarse and free-flowing; wet, it hardens.",
        "storage": "Must keep dry. If water enters, CaSO₄·2H₂O precipitates (caking). Dry storage yields a fine salt mix.",
        "safety": "Watch for oxidation (Ca nitrate) but K₂SO₄ has no reducing power."
    },
    frozenset({"Calcium nitrate", "Mono-ammonium Phosphate"}): {
        "status": "compatible",
        "conditions": "Dry handling; limit moisture.",
        "chemical": "Neutralization: MAP provides NH₄⁺, NO₃⁻ from Ca nitrate. Calcium can precipitate any free phosphate as Ca-phosphate if OH⁻ present.",
        "physical": "Large granular salt mixture. Hygroscopic, so blend cakes in humidity.",
        "storage": "Stable only when dry. Moisture causes a slurry; potential localized hardening.",
        "safety": "No major hazards beyond oxidation potential (like other Ca nitrate mixes). No explosion risk."
    },
    frozenset({"Calcium nitrate", "Di-ammonium Phosphate"}): {
        "status": "compatible",
        "conditions": "Blend dry; keep away from moisture.",
        "chemical": "Diammonium phosphate is basic; Ca can form small amounts of calcium phosphate if pH shifts. Overall inert in dry state.",
        "physical": "Granular mixture with moderate hygroscopicity. Same caking concerns.",
        "storage": "Dry stable; moist blend yields hard lumps (due to insoluble Ca phosphates forming).",
        "safety": "Normal caution: calcium nitrate oxidizer status applies. No combustion risk with DAP."
    },
    frozenset({"Calcium nitrate", "Single Superphosphate"}): {
        "status": "compatible",
        "conditions": "Blend under very low humidity.",
        "chemical": "SSP provides acid; Ca carbonate in SSP (rock phosphate) can neutralize, but some free H₂SO₄ remains. Ca(NO₃)₂ may combine with sulfate to form gypsum if wet.",
        "physical": "Dry blend is granular; if damp, a plaster-like cake forms (gypsum).",
        "storage": "Not stable in moisture: gypsum precipitates onto particles. Should be used quickly or stabilized by keeping very dry.",
        "safety": "Low – mostly salt handling. (No ammonium nitrate present, so no explosion hazard.)"
    },
    frozenset({"Calcium nitrate", "Calcium Carbonate"}): {
        "status": "compatible",
        "conditions": "Blend dry; no acid should be present. Carbonate buffer prevents any AN decomposition.",
        "chemical": "CO₃²⁻ will neutralize any adventitious acid. Dissolved Ca²⁺ simply increases salinity.",
        "physical": "CaCO₃ inert; blend is stable and non-hygroscopic (limestone is not deliquescent).",
        "storage": "Stable solid; no caking. Only extreme humidity causing CaCO₃ wetting possible (it’s largely inert).",
        "safety": "Safe. (No chemical hazard; calcium nitrate’s oxidizing power remains but no fuel present.)"
    },
    frozenset({"Ammonium Sulphate", "Potassium Nitrate"}): {
        "status": "compatible",
        "conditions": "Dry blend; use quickly.",
        "chemical": "No acid-base reaction in dry state. Both have NH₄⁺ (AS) and K⁺, NO₃⁻ (nitrate).",
        "physical": "Good mix of prills; ammonium nitrate content is nil. Both are hygroscopic, so avoid humidity.",
        "storage": "Fairly stable if dry; will cake moderately if moist.",
        "safety": "Low hazard: no strong oxidizer present (AN absent). Normal fertilizer caution only."
    },
    frozenset({"Ammonium Sulphate", "Potassium Chloride"}): {
        "status": "compatible",
        "conditions": "Blend dry; typical handling.",
        "chemical": "No reaction: AS acidic (NH₄)₂SO₄, KCl neutral. Blend will have NH₄HSO₄ formation if any moisture enters.",
        "physical": "Blend flows well; both have similar density. Hygroscopicity moderate (AS is hygroscopic; KCl borderline).",
        "storage": "Stable if dry; prone to caking upon moisture absorption (both salts attract water).",
        "safety": "Safe: no flammables or explosives. (Corrosiveness of AS is minor in solid form.)"
    },
    frozenset({"Ammonium Sulphate", "Potassium Sulphate"}): {
        "status": "compatible",
        "conditions": "Dry mixing and storage recommended.",
        "chemical": "Both are sulphate salts; blend simply contains K₂SO₄ and (NH₄)₂SO₄. No new reactions.",
        "physical": "Blend is granular; little segregation (similar sizes). Very hygroscopic (sulphates). Will cake quickly if damp.",
        "storage": "Not stable in high humidity. Likely to absorb moisture and form hard masses.",
        "safety": "Low hazard (no oxidizers). (Just handle as fertilizer, watch for slippage/dust.)"
    },
    frozenset({"Ammonium Sulphate", "Mono-ammonium Phosphate"}): {
        "status": "compatible",
        "conditions": "Blend dry; limit time in storage.",
        "chemical": "AS is acidic, MAP acidic; no strong reaction but combined acidity is high. May lower pH significantly.",
        "physical": "Hygroscopic blend that is very prone to caking. Both are deliquescent at high humidity.",
        "storage": "Use soon or add anti-caking. Moist blend will become a sticky mass.",
        "safety": "Safe: no dangerous chemicals beyond typical fertilizer. Avoid inhalation of dust."
    },
    frozenset({"Ammonium Sulphate", "Di-ammonium Phosphate"}): {
        "status": "compatible",
        "conditions": "Dry conditions; use promptly.",
        "chemical": "Ammoniacal content from DAP with acidic AS can form ammonium bisulfate if water present.",
        "physical": "Blend flows well; moderate hygroscopicity. Will caked if any moisture.",
        "storage": "Stable if dry; caking on moisture exposure.",
        "safety": "Routine caution (dust inhalation risk). No explosive or toxic reaction."
    },
    frozenset({"Ammonium Sulphate", "Single Superphosphate"}): {
        "status": "limited",
        "conditions": "Avoid moisture; use soon after blending.",
        "chemical": "SSP adds additional acidity to an already acidic AS, forming more gypsum or sulfates on moisture.",
        "physical": "High risk of severe caking into plaster-like brick (ammonium sulfate + acids + moisture).",
        "storage": "Very poor. Even air moisture yields a solid mass.",
        "safety": "Safe (no energetic reaction) but handle carefully to avoid collapse of cake that could hurt workers."
    },
    frozenset({"Ammonium Sulphate", "Calcium Carbonate"}): { # Mapping "Limestone/dolomite"
        "status": "limited",
        "conditions": "Mix when dry; limestone neutralizes acid gradually.",
        "chemical": "CaCO₃ + (NH₄)₂SO₄ react to form CaSO₄ (gypsum) and NH₄₂CO₃. Heat is released.",
        "physical": "Blend starts free-flowing, then will harden as gypsum forms on moisture.",
        "storage": "Not recommended for long-term – gypsum binding happens if even small moisture.",
        "safety": "Moderate: watch for dust and exotherm (neutralization releases heat). (Risk of caking and heat buildup.)"
    },
    frozenset({"Ammonium Sulphate", "Compacted Dolomite"}): { # Mapping "Limestone/dolomite"
        "status": "limited",
        "conditions": "Mix when dry; limestone neutralizes acid gradually.",
        "chemical": "CaCO₃ + (NH₄)₂SO₄ react to form CaSO₄ (gypsum) and NH₄₂CO₃. Heat is released.",
        "physical": "Blend starts free-flowing, then will harden as gypsum forms on moisture.",
        "storage": "Not recommended for long-term – gypsum binding happens if even small moisture.",
        "safety": "Moderate: watch for dust and exotherm (neutralization releases heat). (Risk of caking and heat buildup.)"
    },
    frozenset({"Mono-ammonium Phosphate", "Potassium Chloride"}): {
        "status": "compatible",
        "conditions": "Mix dry; standard precautions (minimize dust).",
        "chemical": "MAP is acidic, KCl neutral – no reaction unless moisture. In wet conditions, could form potassium phosphates.",
        "physical": "Blend flows easily (granular MAP & MOP). Hygroscopic (MAP more than KCl). Possible surface stickiness with humidity.",
        "storage": "Stable if kept dry. If moist, some caking/segregation may occur.",
        "safety": "Safe. (No major risks; just normal fertilizer handling.)"
    },
    frozenset({"Mono-ammonium Phosphate", "Potassium Sulphate"}): {
        "status": "compatible",
        "conditions": "Dry-blend and use immediately; avoid damp.",
        "chemical": "No significant dry reaction. Both supply different nutrients (P and K/S). In water, may form mixed potassium phosphates.",
        "physical": "Coarse mix; MAP fine and K₂SO₄ coarse. Hygroscopic mixture, so prone to caking in humidity.",
        "storage": "Use soon. If stored, add coating to reduce moisture uptake.",
        "safety": "Safe. (Just maintain dryness to prevent caking.)"
    },
    frozenset({"Mono-ammonium Phosphate", "Di-ammonium Phosphate"}): {
        "status": "limited",
        "conditions": "Handle dry; mix carefully. Combine two NPK sources with caution.",
        "chemical": "MAP (NH₄H₂PO₄) is more acidic than DAP ((NH₄)₂HPO₄). In dry form, no reaction; if moist, MAP can partially neutralize DAP releasing heat.",
        "physical": "Mix granules easily. Highly caking: mutual solubility means even slight moisture glues particles.",
        "storage": "Not recommended long-term. Hydration of phosphates leads to extremely hard clumps.",
        "safety": "No toxicity or explosive risk beyond dust. (Exotherm on wetting can be noted.)"
    },
    frozenset({"Mono-ammonium Phosphate", "Calcium Carbonate"}): { # Mapping "Limestone/dolomite"
        "status": "limited",
        "conditions": "Blend dry. Watch for CO₂ release.",
        "chemical": "Acid (MAP) reacts with CaCO₃: forms Ca(H₂PO₄)₂ and CO₂ (acid-base reaction). Generates heat and gas.",
        "physical": "Limestone buffer prevents free acid. Blend warms on mixing, but remains solid.",
        "storage": "Stable; gypsum or carbonates precipitate, no run-off. However, residual acidity can corrode metal over time.",
        "safety": "Moderate: CO₂ evolution may cause pressure in closed bags. Use ventilation."
    },
    frozenset({"Mono-ammonium Phosphate", "Compacted Dolomite"}): { # Mapping "Limestone/dolomite"
        "status": "limited",
        "conditions": "Blend dry. Watch for CO₂ release.",
        "chemical": "Acid (MAP) reacts with CaCO₃: forms Ca(H₂PO₄)₂ and CO₂ (acid-base reaction). Generates heat and gas.",
        "physical": "Limestone buffer prevents free acid. Blend warms on mixing, but remains solid.",
        "storage": "Stable; gypsum or carbonates precipitate, no run-off. However, residual acidity can corrode metal over time.",
        "safety": "Moderate: CO₂ evolution may cause pressure in closed bags. Use ventilation."
    },
    frozenset({"Di-ammonium Phosphate", "Potassium Chloride"}): {
        "status": "compatible",
        "conditions": "Dry blend; typical fertilizer mixing.",
        "chemical": "No acid-base reaction: DAP is mildly alkaline, KCl neutral. Dry, no interaction.",
        "physical": "Blend flows well; DAP finer, KCl coarse. Low hygroscopicity (both are relatively stable compounds).",
        "storage": "Stable under normal conditions (unless very wet).",
        "safety": "Safe. (Standard fertilizer precaution; KCl is inert.)"
    },
    frozenset({"Di-ammonium Phosphate", "Potassium Sulphate"}): {
        "status": "compatible",
        "conditions": "Dry mixing recommended.",
        "chemical": "DAP basic, K₂SO₄ neutral. Dry form has no reaction. In moisture, could form potassium or ammonium phosphates/sulfates.",
        "physical": "Blend flows but DAP dissolves a little in water faster than K₂SO₄. Mild caking risk if damp.",
        "storage": "Good if dry. Moisture will create firm granules (salt bridges).",
        "safety": "Safe for handling. (No flammable or toxic compounds.)"
    },
    frozenset({"Di-ammonium Phosphate", "Compacted Dolomite"}): { # Mapping "Limestone/dolomite"
        "status": "limited",
        "conditions": "Mix dry; proceed cautiously.",
        "chemical": "Basic DAP with CaCO₃ yields phosphates and CO₂. Reaction is slower (P-buffer) but exothermic on moisture.",
        "physical": "Dry mixture of mineral and fertilizer. CO₂ evolution upon moistening may cause disintegration.",
        "storage": "Gypsum and calcium phosphate can precipitate if any acid; dry, stable.",
        "safety": "Moderate: watch for dust and gas. (No major hazard beyond neutralization heat.)"
    },
     frozenset({"Di-ammonium Phosphate", "Calcium Carbonate"}): { # Mapping "Limestone/dolomite"
        "status": "limited",
        "conditions": "Mix dry; proceed cautiously.",
        "chemical": "Basic DAP with CaCO₃ yields phosphates and CO₂. Reaction is slower (P-buffer) but exothermic on moisture.",
        "physical": "Dry mixture of mineral and fertilizer. CO₂ evolution upon moistening may cause disintegration.",
        "storage": "Gypsum and calcium phosphate can precipitate if any acid; dry, stable.",
        "safety": "Moderate: watch for dust and gas. (No major hazard beyond neutralization heat.)"
    },
    # Existing rule from original request
    frozenset({"Di-ammonium Phosphate", "Triple Superphosphate"}): {
        "status": "incompatible",
        "conditions": "Do not blend or store",
        "chemical": "Strong phosphate-based acid-base reaction forming precipitates",
        "physical": "Likely caking and segregation of phosphates",
        "storage": "Blend should be used immediately",
        "safety": "No unusual hazard"
    }
}