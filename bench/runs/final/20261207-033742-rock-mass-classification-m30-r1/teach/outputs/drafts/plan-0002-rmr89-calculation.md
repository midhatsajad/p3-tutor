# Plan 0002: rmr89-calculation (objective O2, 30 minutes)

## Win

By the end, the learner can take a described tunnel rock mass, rate the five basic parameters, add them to a basic RMR, then subtract the orientation adjustment for the drive direction to get the final RMR89 and its class.

## Core

Where the learner starts (record 0001, NOTES.md): they can name the five basic parameters and the sixth (orientation). They still fold orientation into the first sum, and they blur UCS (a rock property) with orientation (a geometry). So the lesson does not re-teach the names (recall only, in the warm-up).

1. **Two steps, two kinds of number.** Five parameters are rated and added (positive points) to give the basic RMR. Orientation is a separate penalty (0 to -12) applied afterwards, and it depends on how the tunnel is aimed, not on the rock alone. Why: this is the learner's stated error. Includes UCS vs orientation: UCS is a rock-material property rated 0 to 15 and added; orientation is geometry between joints and drive, never positive, never in the basic sum.
2. **Rating each of the five from a description.** Look up UCS, RQD, spacing, condition, groundwater in the RMR89 tables and read the right row. Includes two traps: ranges give a single rating per band (no interpolation needed for this lesson), and groundwater is rated by one criterion only (inflow per 10 m, or pressure ratio, or general description), never summed. Why: the sum is only as good as the lookups. Maxima 15, 20, 20, 30, 15 make the basic maximum 100.
3. **Summing to the basic RMR, step by step.** Write each rating, add running totals. Why: preferences demand every intermediate step; the basic RMR is also the number to report before any adjustment.
4. **Choosing the orientation adjustment for a tunnel.** Use the tunnel table: strike perpendicular to axis (drive with dip 45-90: very favourable 0; with dip 20-45: favourable -2; against dip 45-90: fair -5; against dip 20-45: unfavourable -10); strike parallel (dip 45-90: very unfavourable -12; dip 20-45: fair -5); dip 0-20 any strike: fair -5. Ratings: very favourable 0, favourable -2, fair -5, unfavourable -10, very unfavourable -12. Why: this is the sixth step of the objective and the same rock mass gives different finals for different drive directions.
5. **Final RMR and class.** Final = basic + (adjustment, which is zero or negative). Read the class: 81-100 I very good, 61-80 II good, 41-60 III fair, 21-40 IV poor, <21 V very poor. Show that the adjustment can move the class (basic 63, class II; final 58, class III). Why: the objective ends in the "applied" value, and the class is how it is used. Only the class name and range are needed; stand-up times, cohesion and friction are not.

Note for the writer: the rating-table numbers above and in the examples come from the standard Bieniawski 1989 tables as I know them. Check each against the Freiberg PDF (primary) and the PDH notes (secondary) before writing, and cite them. RESOURCES.md says the original 1989 book was not found online.

## Left out

1. Tunnel support recommendations by RMR class (bolt spacing, shotcrete): that is a mission goal; give one sentence pointing to a later lesson.
2. Stand-up time, cohesion and friction-angle estimates per class: not needed to calculate or classify; name the class only; could go in the support lesson.
3. Orientation adjustments for foundations and slopes (0, -2, -7, -15, -25; 0, -5, -25, -50, -60): the objective says the tunnel adjustment; one sentence says other uses have their own tables.
4. Interpolation within rating bands (the continuous charts): adds arithmetic and risks the main error; later refinement.
5. Point-load index as a substitute for UCS: UCS is what the learner knows; skip, or one aside.
6. How to measure RQD, spacing or joint condition in the field or from core, and the condition sub-parameters (persistence, aperture, roughness, infilling, weathering) as separate ratings: the lesson uses the combined descriptions given in the table; field logging is a later lesson.
7. Adjusting RMR for blasting, stress or the Bieniawski 1976 vs 1989 differences (including the 1989 treatment of sub-horizontal joints in tunnel backs): not needed for the calculation; skip.
8. The Q-system and correlations RMR to Q, GSI, or Hoek-Brown: a different objective; skip.
9. Dry-versus-wet basic-setup convention in the PDH notes (groundwater taken as fully dry, orientation 0 for the "basic" value): it conflicts with the learner's five-plus-one framing and would confuse; it is not introduced. If the writer sees it in the secondary source, one sentence warns that some texts define "basic RMR" differently, and that this course uses the five-parameter sum before orientation.
10. Reliability and judgment (scatter in ratings, ranges of RMR): a later lesson.

## Sections

| # | Section / idea | Words | Analogy and applied case | Closing practice |
|---|---|---|---|---|
| 0 | Opening: win, why it matters, big picture; warm-up recalling from 0001 the five basic parameters and the sixth | 300 | Applied: a drive-by view of a tunnel face log turning into one number | Recall check (answers behind a reveal): name the five, name the sixth |
| 1 | Two steps, two kinds of number (idea 1): five rated points add up; orientation is a penalty after. UCS vs orientation | 700 | Analogy: a TBM's rated capacity versus the penalty for boring against the grain; basic RMR is the rock's score, orientation is about how you aim the drive. Applied: same granodiorite, two drives, two finals (preview) | Decision/sort: six tags (UCS, RQD, spacing, condition, groundwater, orientation) into "rated and added to the basic sum" or "applied after"; plus 2 multi-choice items on UCS vs orientation. Feedback explains each |
| 2 | Rating the five parameters (ideas 2 and 3): the table, one groundwater criterion only, running sum | 900 | Analogy: scoring a core log like a medical chart, one box each. Applied: a metro tunnel in sandstone, core log and mapping data turned into ratings | Worked calculation, scaffolded: rate the five for a hydropower access tunnel in schist (say UCS 60 MPa, RQD 68%, spacing 0.15 m, slightly rough with separation <1 mm and highly weathered, 30 L/min per 10 m), step 1 fully done, step 2 set up, rest open, each with the formula `basic RMR = R1 + R2 + R3 + R4 + R5`; two hints; solution gives 7 + 13 + 8 + 20 + 4 = 52 |
| 3 | Orientation adjustment for a tunnel (idea 4): reading the strike and dip relative to the axis and drive direction; the 0 to -12 table | 800 | Analogy: cutting wood along versus across the grain, or a bedding plane dipping into the face vs out of it. Applied: a road tunnel with bedding striking across the axis, driven from the portal with the dip versus against it | Decision, scaffolded: for three joint-set cases, choose strike relation, drive direction, dip band and the rating (cases: perpendicular, with dip 60 degrees; perpendicular, against dip 30 degrees; parallel, dip 60 degrees) with the table row quoted next to each step; answers 0, -10, -12 |
| 4 | Apply after, then read the class (idea 5): full worked example, and the misconception debunk | 850 | Applied: road tunnel in granodiorite: UCS 80 MPa 7, RQD 82% 17, spacing 0.4 m 10, slightly rough slightly weathered 25, dripping 4; basic 7+17+10+25+4 = 63 (class II good); strike perpendicular, against dip 60 degrees, fair -5; final 63 - 5 = 58, class III fair. Every line written out. Contrast: drive with the dip gives 63 and class II. Also an error-spotting box: the "basic" of 58 that has -5 mixed in, and the "basic" with orientation scored as +12 | Error diagnosis (decision/justify): a colleague's sum for a different tunnel includes orientation as a positive 12 and ends in the wrong class; the learner finds the error and fixes it, steps given as: (a) what is wrong with the number, (b) the correct basic sum, (c) the right final and class. Step (a) done for them, rest scaffolded |
| 5 | Faded practice on a new case plus a decision (all ideas) | 700 | Applied: a rail tunnel in gneiss with two drive directions: UCS 150 MPa 12, RQD 92% 20, spacing 1.2 m 15, slightly rough slightly weathered 25, wet 7; basic 79; strike perpendicular, dip 30 degrees: with dip, favourable -2, final 77; against dip, unfavourable -10, final 69 | Task A: calculate both finals, steps faded (the first rating done, the others open with a formula next to each). Task B (decision): both are class II, so decide whether drive direction changes the class here and justify in a sentence. Hints behind reveals; the full solution on demand |
| 6 | Summary (3 to 5 lines), explain-it-yourself prompt, go further (Freiberg PDF as primary; PDH notes; others from RESOURCES.md), a pointer to the next lesson on support, and a close | 250 | None | Prompt: in your own words, why is orientation applied after the five-parameter sum, and why is it never positive? |

Total of the Words column: 300 + 700 + 900 + 800 + 850 + 700 + 250 = 4,500.

Figures (inside the budgets): one SVG in section 3 showing strike, dip and drive direction (plan view plus a section), one small bar or flow figure in section 1 (five boxes summing, then a "minus orientation" box), with captions. Tables in sections 2 and 3 carry the ratings.

## Practice

- Recall (warm-up): five basic parameters, the sixth.
- Sort and decision (section 1): UCS and orientation are put in different bins and the reason is given.
- Worked calculation with fading (section 2): the basic RMR for a hydropower tunnel in schist.
- Decision on a case from the mission (section 3): choose the orientation rating from strike, dip and drive direction for three tunnel joint-set cases.
- Error diagnosis (section 4): find and correct a calculation where orientation is added into the basic sum as a positive 12. This targets the learner's exact error.
- Decision (section 5): after computing both drives of the rail tunnel, decide and justify whether drive direction changes the rock class. The learner's own tunnel-engineering reasoning goes in a sentence.
- Every calculation task follows `LESSONS.md` scaffolding: a lead-in sentence, the first step fully done, the second set up, the rest open, with the formula written next to every open step, and two hints behind separate buttons that never give away the final answer. Multiple-choice options in the section 1 items have equal lengths and the correct option's position varies. None of the lesson's numbers is reused in the quiz (the writer: keep the quiz for fresh values).

## Misconceptions

| Wrong idea | Why tempting | Section |
|---|---|---|
| Orientation is the sixth rating added into the basic sum (so basic RMR includes it) | The sixth is listed next to the five, and addition order does not change the arithmetic | 1 (introduced), 4 (error box and diagnosis task) |
| Orientation is scored like the others, as a positive (or a higher number is better, for example 12 for "very unfavourable") | The other five all have positive points; "-12" sounds like "12" | 3, 4 |
| UCS and orientation are interchangeable "strength" and "direction" factors; orientation is a property of the rock like UCS | Both are looked up from a mapped description | 1 (sort), 4 |
| The basic RMR is the answer to report for the tunnel | It is the number the tutor says to calculate first | 4, 5 |
| Groundwater is rated on all three criteria and summed | The table shows three rows | 2 |
| The orientation penalty depends only on the dip (or only on the strike) | Dip is the number people remember | 3 |
| A small penalty cannot change the class | Penalties are only 0 to -12 | 4 (63 to 58 crosses 60), 5 (here it does not, which is the point of the decision) |

## Total

30 minutes; 4,500 words (300 + 700 + 900 + 800 + 850 + 700 + 250).
