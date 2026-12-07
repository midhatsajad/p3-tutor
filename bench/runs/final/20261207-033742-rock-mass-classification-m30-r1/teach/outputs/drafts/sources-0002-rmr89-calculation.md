# Sources for lesson 0002, rmr89-calculation (objective O2)

Sources read in this session (all fetched, pages viewed as images because the PDFs have no readable text layer):

- F = Freiberg: "Rock mass classification systems", Abbas and Konietzky, TU Bergakademie Freiberg, updated 11 Sep 2017. https://tu-freiberg.de/sites/default/files/2023-11/10_Rock_mass_classification_systems_5_0.pdf . RMR on PDF pages 13-16 (document pages 11-15). Table 5 (a) to (f) is the RMR89 table, credited "(Bieniawski, 1989)".
- M = Milne: "Rock Mass Characterization for Underground Hard Rock Mines", Milne, Hadjigeorgiou and Pakalnis. https://academicweb.nd.edu/~cneal/uwa/RockMassChar.pdf . Text only; its Table 2 (full RMR89 table) is not in the text I could view.
- J = Al-Jawadi: "Lecture 12 RMR System", University of Mosul. https://uomosul.edu.iq/en/petroleumengineering/wp-content/uploads/sites/8/2023/10/Lecture-12-RMR-System.pdf . Slides reproduce Bieniawski's 1989 summary table (A to F) as an image. It is a third source, not in RESOURCES.md; use it as the cross-check for the tables.

## Claims

### Section 0: opening and warm-up

1. The RMR system uses six parameters: UCS of intact rock, RQD, discontinuity spacing, discontinuity condition, groundwater, orientation of discontinuities relative to the structure.
   Source: F, 1.7.5 (document p. 12), https://tu-freiberg.de/sites/default/files/2023-11/10_Rock_mass_classification_systems_5_0.pdf ; J slide "Classification Procedure", https://uomosul.edu.iq/en/petroleumengineering/wp-content/uploads/sites/8/2023/10/Lecture-12-RMR-System.pdf
   Both list the same six in the same order; the sixth is orientation. Status: supported.

2. RMR = sum of the classification parameter ratings + discontinuity orientation adjustment.
   Source: F, Table 5 foot of part (f) (p. 14): "RMR = Σ (classification parameters) + discontinuity orientation adjustment". M section 2.2 (https://academicweb.nd.edu/~cneal/uwa/RockMassChar.pdf) says the five ratings are added, and the value "can be modified" for orientation in tunnelling. Status: supported.

### Section 1: two steps, two kinds of number

3. The five basic parameters have maximum ratings of 15 (UCS), 20 (RQD), 20 (spacing), 30 (condition) and 15 (groundwater), so the basic maximum is 100.
   Source: F Table 5(a) (p. 13), J table A; M Table 1, 1989 column (15, 20, 20, 30, 15). 15+20+20+30+15 = 100 (my arithmetic). Status: supported.

4. The tunnel orientation adjustment runs from 0 to -12, never positive: very favourable 0, favourable -2, fair -5, unfavourable -10, very unfavourable -12.
   Source: F Table 5(d) (p. 14); J table B "Tunnels & mines" row; M Table 1 gives 0-12 for tunnels in 1975, 1976 and 1989. Status: supported.

5. The orientation adjustment was developed for tunnelling and estimates how favourable the discontinuity orientation is with respect to the tunnel (so it depends on the drive, not only on the rock).
   Source: M section 2.2, https://academicweb.nd.edu/~cneal/uwa/RockMassChar.pdf . Also F Table 5(c) is titled "Effects of joint orientation in tunnelling" and is keyed to strike relative to the tunnel axis and drive direction. Status: supported.

6. UCS is a property of the intact rock material, a different kind of parameter from orientation of discontinuities relative to the engineered structure.
   Source: F 1.7.5 (p. 12) lists "uniaxial compressive strength of the intact rock" and "Orientation of discontinuities relative to the engineered structure" as separate parameters; F Table 5(a) puts UCS under "Strength of intact rock material". Status: supported.

7. A higher rating means better rock mass conditions (for the five parameters).
   Source: F p. 12: "a higher value represents better rock mass conditions". Status: supported.

### Section 2: rating the five parameters (RMR89 Table 5a, as in Bieniawski 1989)

8. UCS ratings: >250 MPa 15; 100-250 MPa 12; 50-100 MPa 7; 25-50 MPa 4; 5-25 MPa 2; 1-5 MPa 1; <1 MPa 0.
   Source: F Table 5(a) (p. 13); J table A. Identical in both. Status: supported.

9. RQD ratings: 90-100% 20; 75-90% 17; 50-75% 13; 25-50% 8; <25% 3.
   Source: F Table 5(a); J table A. Identical. Status: supported.

10. Joint (discontinuity) spacing ratings: >2 m 20; 0.6-2 m 15; 0.2-0.6 m 10; 0.06-0.2 m 8; <0.06 m 5.
    Source: F Table 5(a); J table A (given as >2 m, 0.6-2 m, 200-600 mm, 60-200 mm, <60 mm). Identical. Status: supported.

11. Condition of discontinuities, combined descriptions: 30 = not continuous, very rough, no separation, unweathered walls; 25 = slightly rough, separation <1 mm, slightly weathered walls; 20 = slightly rough, separation <1 mm, highly weathered walls; 10 = slickensided, or gouge <5 mm thick, or separation 1-5 mm, continuous; 0 = soft gouge >5 mm thick, or separation >5 mm, continuous.
    Source: J table A (cleanest wording); F Table 5(a) has the same ratings and bands, but its 25-band text reads "Slightly weathered surfaces, slightly weathered, separation <1 mm", which looks like a typo for "slightly rough". Use J's wording for "slightly rough, slightly weathered". Status: supported.

12. Groundwater ratings: 15 / 10 / 7 / 4 / 0. Inflow per 10 m of tunnel: none, <10, 10-25, 25-125, >125 L/min. Joint water pressure over major principal stress: 0, <0.1, 0.1-0.2, 0.2-0.5, >0.5. General conditions: completely dry, damp, wet, dripping, flowing.
    Source: F Table 5(a) (writes the first two bands "<10" and "0-0.1"); J table A. Same ratings and bounds. Status: supported.

13. Groundwater is rated from one of the three criteria (inflow, pressure ratio, general description), not summed.
    Source: J table A links the three rows with "or" and gives a single rating row; F Table 5(a) likewise shows one rating row for the three. No page states "do not sum" in words. Status: supported.

14. Each band gives one rating (discrete lookup); the original method also has continuous charts that allow interpolation.
    Source: M section 2.1 and Figure 2 (https://academicweb.nd.edu/~cneal/uwa/RockMassChar.pdf) shows a chart relating spacing and RQD with ratings of regions; neither F nor J mentions interpolation. The "discrete lookup is acceptable" claim comes only from the table form itself. Status: partly supported. Lesson should say "this lesson reads the table bands" and not state that interpolation is wrong.

15. Worked example, schist tunnel: UCS 60 MPa gives 7; RQD 68% gives 13; spacing 0.15 m gives 8; slightly rough, separation <1 mm, highly weathered gives 20; 30 L/min per 10 m gives 4 (25-125 band); sum 52.
    Source: rows of claims 8 to 12 (F and J); sum 7+13+8+20+4 = 52 checked by me. Status: supported.

### Section 3: orientation adjustment for a tunnel

16. Tunnel orientation classes: strike perpendicular to axis, drive with dip, dip 45-90: very favourable; with dip, dip 20-45: favourable; against dip, dip 45-90: fair; against dip, dip 20-45: unfavourable; strike parallel to axis, dip 45-90: very unfavourable; parallel, dip 20-45: fair; dip 0-20 irrespective of strike: fair.
    Source: F Table 5(c) (p. 14); J table F. Identical. Status: supported.

17. Numeric tunnel adjustments: very favourable 0, favourable -2, fair -5, unfavourable -10, very unfavourable -12.
    Source: as claim 4. The three plan cases check out: perpendicular, with dip 60 degrees gives very favourable 0; perpendicular, against dip 30 degrees gives unfavourable -10; parallel, dip 60 degrees gives very unfavourable -12; perpendicular, against dip 60 degrees gives fair -5; perpendicular, with dip 30 degrees gives favourable -2. Status: supported.

18. Dip bands are 0-20, 20-45 and 45-90 degrees.
    Source: F Table 5(c); J table F. The bands share their end values (45 and 20), so the lesson should use dips clear of 20 and 45 (the plan's 30 and 60 are fine). Status: supported.

19. In 1989 the assessment of sub-horizontal joints was changed from unfavourable to fair for the stability of tunnel backs.
    Source: M section 2.2. Consistent with the "dip 0-20: fair" row in F and J. Plan leaves this out; use at most one aside. Status: supported.

20. Other uses (foundations, slopes) have their own adjustment rows.
    Source: F Table 5(d): foundations 0, -2, -7, -15, -25; slopes 0, -5, -25, -50, -60. J table B shows foundations the same, slopes 0, -5, -25, -50 and an empty last cell. The lesson should only say that other rows exist and not quote the numbers. Status: partly supported (slopes' last value differs between sources).

### Section 4: final RMR and class

21. Classes: 81-100 class I very good rock; 61-80 II good rock; 41-60 III fair rock; 21-40 IV poor rock; below 20 (F) or below 21 (J) class V very poor rock.
    Source: F Table 5(e) (p. 14) gives "<20"; J table C gives "<21". F Table 6 also gives "RMR: <20". The two differ in the label only: for whole-number RMR values the class V range is 20 or less in both, and F's printed 21-40 and "<20" leave 20 unlabelled. The lesson should write "20 or less" (or "below 21") and avoid a final RMR of exactly 20. The plan's "<21" matches J. Status: sources differ.

22. Final RMR = basic RMR + orientation adjustment (adjustment zero or negative), and the class is read from the final value.
    Source: F Table 5 formula under (f); class table claim 21. Status: supported.

23. Worked example, granodiorite road tunnel: 7 + 17 + 10 + 25 + 4 = 63 (class II); with -5 the final is 58 (class III, since 58 is in 41-60). Contrast: drive with the dip gives 0, final 63, class II.
    Source: ratings follow claims 8 to 12 (UCS 80 gives 7; RQD 82 gives 17; spacing 0.4 m gives 10; slightly rough, slightly weathered gives 25; dripping gives 4); orientation per claim 16/17; class per claim 21. Arithmetic checked by me. Status: supported.

24. The same rock mass gives different finals for different drive directions; the penalty can change the class.
    Source: follows from claims 16, 17, 21 and example 23 (63 vs 58 crosses the 60/61 boundary). Not stated as a general point in any source. Status: supported (derived).

### Section 5: faded practice

25. Rail tunnel in gneiss: UCS 150 MPa 12; RQD 92% 20; spacing 1.2 m 15; slightly rough slightly weathered 25; wet 7; basic 79. Perpendicular strike, dip 30: with dip -2 gives 77; against dip -10 gives 69; both in 61-80, class II.
    Source: claims 8 to 12, 16, 17, 21. Sum 12+20+15+25+7 = 79 checked by me. Status: supported.

### Other statements in the plan

26. "Basic RMR" is the sum of the first five parameters, before the orientation adjustment; some texts define it differently.
    Source: no page I read uses the phrase "basic RMR" for this. F calls the six "basic parameters" and writes the sum plus adjustment. M section 3 describes RMR' (RMR without the orientation factor and with groundwater set to a dry-condition value) for mining. PDH notes did not load, so the "dry-wet basic setup" claim is unverified. The lesson should define the term itself ("in this course, the five-parameter sum") rather than attribute it to the sources. Status: partly supported.

27. RMR class feeds support selection (a later lesson); only a pointer sentence is needed.
    Source: F Table 6 (p. 15) gives excavation and support guidelines per class for a 10 m span horseshoe tunnel at under 900 m depth by drill and blast; F p. 12 says RMR guidelines depend on depth, size, shape and method of excavation. Status: supported.

## Failed or unsupported

Links that did not load or were unreadable:

- PDH Online notes, https://pdhonline.com/courses/c552/Rock%20Engineering%20-%20Rock%20Mass%20Classifications%20and%20Properties.pdf : WebFetch failed ("maxContentLength size of 10485760 exceeded"). Not cited. Claim 26's "some texts define basic RMR with groundwater dry and orientation 0" is therefore not checked against it.
- Freiberg PDF: the WebFetch text extraction returned nothing usable (compressed streams), but the downloaded file could be opened as page images, so it is cited from those images. Its Table 5(a) is printed rotated; I read it from the page image.
- Milne PDF: loaded as text and figures, but its Table 2 (full RMR89 tables) is not in the pages I viewed, so Milne supports only structure and history (claims 2, 3, 4, 5, 14, 19, 26), not the table values.
- Wikipedia (https://en.wikipedia.com/wiki/Rock_mass_rating) was not fetched; no claim depends on it.
- Bieniawski's 1989 book: not read. The J slide credits the table as Bieniawski's; F credits it "(Bieniawski, 1989)". Treat the table values as confirmed by two secondary reproductions that agree, not by the book.

Plan claims without full support or needing change:

- Class V boundary: plan says "<21"; F says "<20"; J says "<21" (claim 21). Write "20 or less" or "below 21".
- "No interpolation needed / ranges give a single rating per band" (claim 14): the original method has continuous charts (M Figure 2); the lesson should present band lookup as this lesson's simplification, not as the rule of the method.
- Slopes adjustment numbers (claim 20): sources differ on the last value; the plan already leaves these out, keep them out.
- The plan's phrase "slightly rough slightly weathered" for 25 matches J, not the F typo (claim 11).
- Terminology "basic RMR" (claim 26): not supported by any source read as a standard term.
- Analogies (TBM rated capacity, cutting wood across the grain) are the writer's illustrations, not sourced claims.

## Conditions

- All ratings (claims 8-12) are the RMR89 table (Bieniawski 1989) as reproduced in F (2017 lecture notes) and J (university slides). They apply to the RMR89 version only, not to the 1973, 1975 or 1976 versions: M Table 1 shows the weightings changed over time (for example groundwater 10 in 1976, 15 in 1989; condition 25 in 1976, 30 in 1989; spacing 30 in 1976, 20 in 1989). The lesson should name the version.
- Boundary values: bands share end values (UCS 100, 50, 25; RQD 75, 50, 25, 90; spacing 0.6, 0.2, 0.06; groundwater 10, 25, 125; dips 20 and 45). The sources do not say which band takes the boundary. Use input values inside bands. Illustration: the plan's worked values (UCS 60, 80, 150 MPa; RQD 68, 82, 92%; spacing 0.15, 0.4, 1.2 m; dips 30 and 60 degrees) are all inside bands.
- Groundwater is for one criterion only; use the one the case describes (the plan's cases use L/min per 10 m or a description word). Illustration for "30 L/min per 10 m" (band 25-125, rating 4).
- Worked totals (52; 63 then 58; 79 then 77 and 69) are illustrations built from the table; they are not data from any source. Present them as illustrations.
- Tunnel orientation adjustments (0, -2, -5, -10, -12) apply to tunnels and mines only, with dip and strike measured relative to the tunnel axis and drive direction. Foundations and slopes use other rows.
- Class ranges (81-100, 61-80, 41-60, 21-40, 20 or less) apply to the final RMR (basic plus orientation). F Table 5(e) is the class table in the primary source; the V label differs by one (claim 21).
- Stand-up time, cohesion and friction by class (F Table 5(f)) and support (F Table 6: 10 m span horseshoe tunnel, drill and blast, depth under 900 m) are left out of this lesson; if the support pointer sentence mentions them, state those conditions and say "illustration".
- Source dates: F updated 11 Sep 2017; J slides undated (page hosted 2023-10); M published before 2000 (cites 1994 and 1993 work). Checked 2026-12-06.
