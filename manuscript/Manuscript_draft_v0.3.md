> **DRAFT v0.3 — internal review draft after the Gate B re-review of v0.2 (minor revision); target journal re-selection is recorded in 目标刊推荐.md; author block and declarations to be finalised.** Prepared 2026-12-25 for round-012 candidate 1. Author-date citations, 8 main tables plus Table 2B, 3B and 4B, 5 figure legends. Descriptive ecological analysis; no causal claims.

# Injury type composition of non-fatal and fatal occupational accidents across 21 economic sectors in 31 European countries, 2014 and 2024: a descriptive ecological analysis

**Running title:** INJURY TYPE BY SECTOR AND SEVERITY IN EUROPE

**Authors and affiliations:** [To be confirmed]

**Correspondence:** [To be confirmed]

---

## Abstract

Injury type profiles of occupational accidents across sectors and severity have not been described at country level in Europe. We analysed the Eurostat European Statistics on Accidents at Work table hsw_n2_07 (21 one-digit sectors, 31 countries, 2014 and 2024). Shares of the 12 classified injury types used the 12-type sum and the reported total as co-primary denominators (unspecified share ≤20%). In 2024, 28 countries covered non-fatal accidents (D_GE4) and 20 fatal accidents (FAT). Wounds and superficial injuries led among D_GE4 accidents (median 41.81% of the 12 classified injury types; 39.93% of the reported total) and multiple injuries among FAT (45.13%; 41.25%). Within the same country-year, the FAT minus D_GE4 difference was +44.75 points for multiple injuries, +19.96 for concussion and internal injuries and -38.73 for wounds (20 pairs, p < 0.001; reported-total +38.76, +18.36 and -38.51). The wound difference was negative in all 11 sectors and the multiple-injury difference positive in seven (nominal q < 0.05; descriptive); 2014 differences had the same direction. No injury type changed significantly between 2014 and 2024 after multiplicity adjustment. Sector medians were descriptive and fatal sector estimates rested on small counts. Injury type composition differed consistently by severity across Europe.

**Keywords:** Occupational accidents; Injury type; Severity; Eurostat; ESAW; Europe

---

## 1. Introduction

Occupational injuries remain a substantial component of the work-related burden of disease and death. Global estimates for 2019 attributed 2.9 million deaths to work-related causes, including 0.32 million from occupational injuries (Takala et al., 2023). The type of injury recorded in national accident statistics describes the physical nature of the harm, such as wounds and superficial injuries, fractures, dislocations and sprains, concussion and internal injuries, or multiple injuries, and it is one dimension used to set prevention priorities (European Commission, Eurostat, 2013). Cross-country comparisons of how the injury type composition of recorded accidents differs between economic sectors and between fatal and non-fatal events are nevertheless scarce.

European accident statistics are compiled under the European Statistics on Accidents at Work (ESAW) framework, which covers non-fatal accidents with more than three calendar days of absence and fatal accidents and records the type of injury, the injured body part, the working environment, the deviation that preceded the accident and the contact mode (European Commission, Eurostat, 2013). Eurostat publishes table hsw_n2_07, 'Accidents at work by NACE Rev. 2 activity and type of injury', covering 31 countries from 2014 (Eurostat, 2022). The injury-type variable contains 12 classified categories, a category for other specified injuries and a category for no information. The injury type records the physical nature of the injury and is distinct from the body part and from the event variables; a fall, for example, may result in a wound, a fracture or a concussion depending on the circumstances.

The official Statistics Explained product on causes and circumstances of accidents at work reports the distribution of injury types for the European Union aggregate and shows injury type shares for ten selected sectors for non-fatal accidents in 2023; it also notes that a high share of no-information responses makes shares lower-bound estimates (Eurostat, 2025). That product does not describe the country-level distribution of injury types, the dispersion between countries, the within-country contrast between fatal and non-fatal injury profiles, sector-specific country medians, or changes over time. National and European differences in accident reporting and coding are documented: the reliability and validity of ESAW coding have been examined (Molinero-Ruiz et al., 2015), Eurostat and national agricultural accident statistics vary with inclusion criteria and under-reporting (Merisalu et al., 2019), under-reporting of non-fatal injuries in Sweden was more common among precarious workers (Kreshpaj et al., 2021), and the added value of ESAW variables has been illustrated in the mining and quarrying sector (Jacinto and Guedes Soares, 2008).

Studies of cross-country variation in European occupational accidents have analysed total counts and rates and their association with national social, cultural and labour-market conditions (Coelho, 2017; Castaldo et al., 2023) and the cross-national determinants of fatal injury rates (Isik, 2026). A separate strand of work examines severity. Fatal and non-fatal accidents have been compared with respect to causation (Salminen et al., 1992) and to outcomes and causes in major-hazard events (Bellamy, 2015); multiple fatal accidents have been analysed in Italy (Manni et al., 2026), and multiple injuries have been studied in hospital-based occupational injury data from Türkiye (Aydoğan et al., 2026). Eurostat-based statistical indicators for the construction sector described injury types and body parts for one year and the EU-28 aggregate (Mitrevska et al., 2023). In the safety-science literature, occupational accident frequency has been modelled (Attwood et al., 2006), accident causation models have been reviewed (Fu et al., 2020), and evidence-based accident prevention has been demonstrated for hazardous chemical storage (Wang et al., 2022). None of these studies provides a sector-by-country description of injury type composition across European countries, nor a within-country paired comparison of fatal and non-fatal injury profiles by sector.

The present study describes the injury type composition of recorded non-fatal (D_GE4) and fatal (FAT) occupational accidents in 31 European countries in 2014 and 2024 using the Eurostat ESAW table hsw_n2_07. It asked: (i) how the 12 classified injury types are distributed among recorded accidents nationally and across 21 NACE one-digit sectors in 2024 and 2014; (ii) whether the fatal and non-fatal injury type profiles differ within the same country-year, nationally and by sector; (iii) whether the composition changed between 2014 and 2024 within countries; and (iv) how sensitive the results are to the denominator, the threshold applied to the unspecified injury type share, small fatal counts, the 2014 break-in-series flags, the country set, the sector filter and the EU27 aggregate. A data check showed that in some country-years all recorded accidents were classified as no information or as other; zero shares in these country-years would be treated as true zero values if the unspecified category were ignored. The main analysis therefore uses the 12 classified injury types as the main denominator, separates non-reporting from true zeros, and reports the excluded country-years in full. The analysis is descriptive and ecological. It does not estimate incidence or individual risk and makes no causal claims.

---

## 2. Data and methods

### 2.1 Data source and indicators

The analysis used published aggregate statistics from Eurostat table hsw_n2_07, 'Accidents at work by NACE Rev. 2 activity and type of injury' (DOI 10.2908/HSW_N2_07), last updated on September 25, 2026 (Eurostat, 2022). Definitions and recording rules follow the ESAW summary methodology (European Commission, Eurostat, 2013). Data were retrieved from the Eurostat dissemination API (JSON-stat 2.0 format) on December 25, 2026 for 31 two-letter country codes (AT, BE, BG, CH, CY, CZ, DE, DK, EE, EL, ES, FI, FR, HR, HU, IE, IS, IT, LT, LU, LV, MT, NL, NO, PL, PT, RO, SE, SI, SK and UK) and for the aggregate code EU27_2020. Counts refer to unit NR. The analysis covered the years 2014 and 2024.

The NACE Rev. 2 activity dimension includes TOTAL, 21 one-digit sections (A to U) and unknown activity. The injury dimension includes 12 classified categories, OTH (other specified injuries), UNK (no information) and TOTAL. The 12 classified categories are: wounds and superficial injuries (INJ010); bone fractures (INJ020); dislocations, sprains and strains (INJ030); traumatic amputations (INJ040); concussion and internal injuries (INJ050); burns, scalds and frostbite (INJ060); poisonings and infections (INJ070); drowning and asphyxiation (INJ080); effects of sound, vibration and pressure (INJ090); effects of temperature extremes, light and radiation (INJ100); shocks, fright, violence, aggression, threat, presence (INJ110); and multiple injuries (INJ120). Two severity categories were analysed: non-fatal accidents with more than three calendar days of absence (D_GE4) and fatal accidents (FAT).

For each classified injury type c, the main share was calculated with the sum of the 12 classified injury types as the denominator:

$$\text{Share}_{c} = \frac{N_{c}}{\sum_{k=1}^{12} N_{k}}$$

Two further denominators were reported alongside: the sum of the 12 classified types plus OTH (s13), and the official reported total (TOTAL). The 12-type sum and the reported total were treated as co-primary denominators: national composition and paired differences are reported with the 12-type sum as the main denominator and repeated with the reported total as the common denominator that includes OTH and UNK in the denominator (Table 2B, Table 3B). Secondary indicators were the unspecified share (UNK divided by TOTAL), the coverage ratio (12-type sum divided by TOTAL) and the residual share (one minus the coverage ratio minus the unspecified share). Shares describe the composition of recorded accidents within the stated denominator and are not incidence rates: the data contain no employment denominator.

### 2.2 Sample construction and definitions

A country-year was valid when TOTAL was greater than zero and the 12-type sum was greater than zero. A country-year was included in the main sample when it was valid and UNK divided by TOTAL was at most 0.20 (compared at four decimal places). Threshold sensitivity samples used thresholds of 0.10 and 0.05. Fatal-count sensitivity subsets restricted the main FAT sample to country-years with at least 20 fatal accidents and, alternatively, at least 10 fatal accidents.

At sector level, a country-year-sector row was included when the row was valid (sector TOTAL > 0 and sector 12-type sum > 0) and its sector-level unspecified share was at most 0.20. The sector analysis of D_GE4 covered all 21 NACE one-digit sections; a country-year-sector FAT estimate was reported in the main tables only for the 11 sections with at least 10 main-sample countries in 2024 (A, B, C, E, F, G, H, I, M, N and O). The remaining sections were retained in the result files and summarised in a supplementary table.

The dataset covers 2014 to 2024 in other Eurostat tables, and the comparison years here are 2014 and 2024. A break-in-series flag (b) was present in 2014 for all sector and injury type cells in five countries (BE, EL, FR, NL and NO) and in none of the 2024 cells. The 2014 main sample includes the United Kingdom; the United Kingdom has no 2024 rows. Because the 2014 break-in-series flags and the missing 2024 United Kingdom data confound the time comparison, the primary 2014 to 2024 analysis was restricted to countries whose 2014 record carried no break-in-series flag and which were in the main sample in both years (23 countries for D_GE4 and 17 for FAT; Table 4B); the unrestricted common panel (27 and 19 countries; Table 4) is reported as a sensitivity analysis.

### 2.3 Analysis plan and outcomes

Outcomes were specified in a dated analysis plan (December 25, 2026) before the analysis and provided as supplementary material; the analysis was not publicly registered. Five primary outcomes were pre-specified: P1, the 2024 within-country-year FAT minus D_GE4 difference in the share of multiple injuries (INJ120); P2, the corresponding difference for concussion and internal injuries (INJ050); P3, the corresponding difference for wounds and superficial injuries (INJ010); P4, the 2024 sector-level within-country-year FAT minus D_GE4 difference in the INJ010 share; and P5, the corresponding sector-level difference for INJ120.

Secondary outcomes were: S1, the 2014 national repeat of INJ120, INJ050 and INJ010 paired differences; S2, the sector leading injury type profile (2024 and 2014; D_GE4 for all 21 sections, FAT for the 11 eligible sections), with the top two types reported and a single leading type claimed only when the gap between the top two medians was at least 5 percentage points; S3, the 2014 to 2024 within-country paired change in the national main samples (D_GE4 and FAT), estimated in the primary restricted trend sample (countries without a 2014 break-in-series flag in the main sample in both years) and repeated in the unrestricted common panel; S4, the 2014 to 2024 sector-level paired change in INJ010 and INJ120 for sections with at least 10 common countries; S5, the between-country dispersion and the distribution of the unspecified injury type share; and S6, the unspecified-share thresholds of 10% and 5% and the fatal-count thresholds.

The pre-specified decision rule was to report a paired difference as a composition difference when its direction was consistent and its bootstrap 95% confidence interval excluded zero; otherwise estimates were reported descriptively. P-values from the Wilcoxon test were reported for all paired contrasts, and the Benjamini–Hochberg q value was computed within the 12-type family for national paired differences and paired changes, and within the 11-sector family for each of INJ010 and INJ120 in sector-level paired differences. Significance was judged against the pre-specified primary outcomes and the q values. Given the small fatal counts in sector-level FAT cells (median 1 to 13.5 fatal accidents per country-year-sector), sector-level paired differences are reported descriptively and their q values are not interpreted as confirmatory evidence.

### 2.4 Statistical analysis

Composition shares were summarised across countries by the median and quartiles (Q1 and Q3, same index-based method throughout) and the number of countries contributing (n). Percentile 95% confidence intervals (CIs) for medians and median differences were obtained by a nonparametric bootstrap that resampled countries with replacement (2,000 replicates, seed 20261225); the same replicates were used across injury types within a comparison. Paired differences (FAT minus D_GE4 within country-year) and paired changes (2024 minus 2014 within country) were tested with the Wilcoxon signed-rank test (normal approximation with tie correction), a paired sign-flip permutation test (20,000 permutations) and the sign test, all two-sided. For pooled contrasts in which a country contributed several years, the unit of testing was the country mean. Wilson 95% binomial intervals were calculated for 2024 FAT country-level shares and summarised by the median of their lower and upper bounds.

Sensitivity analyses covered: alternative denominators (s13 and TOTAL); unspecified-share thresholds of 10% and 5%; fatal-count thresholds of at least 20 and at least 10 fatal accidents (national); exclusion of the 2014 break-flagged countries (BE, EL, FR, NL, NO); a fixed panel of countries in the main sample in both 2014 and 2024 (27 for D_GE4 and 19 for FAT); exclusion of one country at a time; the sector-level filter comparison (sector-row main filter versus country-year main filter); a pooled 2014 and 2024 sector FAT profile based on pooled counts; count-weighted paired means; the EU27_2020 aggregate benchmark; leading-type classification in the valid sample without the unspecified-share threshold; and exclusion of DE, IS and IT. The co-primary reported-total series and the restricted trend sample were computed from the same panel with the same estimators and seed (addendum_v02.py, results_v02_addendum.json). Analyses were performed in Python 3.14.7 with NumPy 2.5.3, pandas 3.1.1 and SciPy 1.18.1.

### 2.5 Study size, bias and missing data

All country-years, country-year-sectors and countries with a valid distribution under the stated rules were included; no a priori sample size or power calculation was performed. In 2024 the national main sample included 28 countries for D_GE4 and 20 countries for FAT; in 2014 it included 28 countries for D_GE4 and 25 for FAT. Potential sources of bias include differences between national reporting systems in the recording and classification of injury types, the proportion of accidents coded as no information (markedly higher for FAT than for D_GE4), break-in-series flags, small fatal counts at national and sector level, changes in the country set over time, and ecological confounding by sector structure, employment and reporting practice. Missing values were not imputed. The study is reported in line with the STROBE statement (von Elm et al., 2007).

---

## 3. Results

### 3.1 Sample coverage, reporting completeness and flags

The country-year-sector matrix contained 1,364 rows (31 countries × 2 years × 22 NACE codes: TOTAL plus 21 one-digit sections). The TOTAL rows numbered 62: 31 countries in 2014 and 30 in 2024; the United Kingdom had no 2024 rows (22 sector rows absent). Table 1 summarises the sample flow. For 2024 D_GE4, all 30 countries with data were valid and 28 entered the main sample (CH and NO excluded, unspecified share > 20%); with thresholds of 10% and 5% the samples were 26 and 25 countries. For 2024 FAT, 28 countries were valid and 20 entered the main sample; IE (29 fatal accidents, all recorded as no information) and LU (4 fatal accidents, all recorded as other) were invalid because the 12-type sum was zero, and BE, CH, CZ, DK, FR, HR, IT and NO exceeded the 20% threshold. With FAT thresholds of 10% and 5% the main samples were 19 and 14 countries; with at least 20 and at least 10 fatal accidents they were 15 and 17 countries. In 2014, 31 countries were valid for both severities: the D_GE4 main sample included 28 countries (CH, NO and SE excluded), and the FAT main sample included 25 countries (CH, DK, FR, LU, NO and SE excluded); with FAT thresholds of 10% and 5% the samples were 18 and 16 countries, and with at least 20 and at least 10 fatal accidents they were 21 and 22 countries.

Table 1 Panel C shows reporting completeness. Among valid country-years, the median unspecified injury type share was 1.21% for 2014 D_GE4 (Q1 0.20%; Q3 3.14%; maximum 95.20% in CH; 4 country-years above 10% and 3 above 20%), 4.56% for 2014 FAT (Q1 0.00%; Q3 17.80%; maximum 57.05% in FR; 13 above 10% and 6 above 20%), 1.13% for 2024 D_GE4 (Q1 0.12%; Q3 3.06%; maximum 95.21% in CH; 4 above 10% and 2 above 20%) and 4.03% for 2024 FAT (Q1 0.00%; Q3 25.00%; maximum 74.10% in FR; 9 above 10% and 8 above 20%). In 2024 the FAT countries with an unspecified share above 10% were BE, CH, CZ, DK, FR, HR, IT, LV and NO; the D_GE4 countries above 10% were CH, DK, IE and NO. A break-in-series flag was present in 2014 for BE, EL, FR, NL and NO in all sector and injury type cells; no flag was present in 2024.

### 3.2 National injury type composition

Table 2 and Figure 2 show the national composition of the main samples. In 2024 D_GE4 (n = 28), the highest median shares were wounds and superficial injuries (INJ010, 41.81%; Q1 31.20%; Q3 46.73%; bootstrap 95% CI 34.29–45.48; lowest 11.23% in NL, highest 62.68% in MT), dislocations, sprains and strains (INJ030, 25.40%; 19.91–35.00; CI 21.02–34.42; lowest 11.10% in RO, highest 47.73% in IE) and bone fractures (INJ020, 18.16%; 12.70–24.08; CI 14.18–22.62; lowest 3.15% in MT, highest 40.57% in BG). Concussion and internal injuries (INJ050) had a median of 2.87% (1.40–6.37), burns, scalds and frostbite (INJ060) 2.13% (1.72–2.59) and multiple injuries (INJ120) 1.49% (0.45–1.85); the remaining types each had a median below 1%. With the reported total (TOTAL) as denominator, the 2024 D_GE4 median shares were 39.93% for INJ010, 24.55% for INJ030, 17.47% for INJ020, 2.80% for INJ050 and 1.38% for INJ120, the same ordering as with the 12-type sum (Table 2B).

In 2024 FAT (n = 20), multiple injuries (INJ120) had a median of 45.13% (Q1 19.12%; Q3 57.14%; CI 26.59–55.30; lowest 0.00% in DE, highest 100.00% in CY), concussion and internal injuries (INJ050) 24.68% (20.00–29.68; CI 20.34–29.12; lowest 0.00% in CY, highest 75.00% in MT), bone fractures (INJ020) 6.45% (0.00–14.71), drowning and asphyxiation (INJ080) 4.90% (0.00–6.41), wounds and superficial injuries (INJ010) 3.34% (0.75–8.33; highest 40.00% in IS), shocks and related effects (INJ110) 2.24% and burns (INJ060) 0.73%; the remaining types had a median of 0.00%. With the reported total as denominator, the 2024 FAT median shares were 41.25% for INJ120, 22.59% for INJ050, 5.49% for INJ020, 4.19% for INJ080 and 3.15% for INJ010 (Table 2B).

In 2014 the ordering was similar. For D_GE4 (n = 28), the top three were INJ010 41.26% (Q1 27.56%; Q3 43.91%; CI 29.40–43.07), INJ030 25.44% and INJ020 17.58%, followed by INJ050 4.90% and INJ060 2.58%; INJ120 was 0.85%. For FAT (n = 25), INJ120 was 38.46% (22.22–47.83; CI 23.37–43.91), INJ050 30.08% (15.79–39.62; CI 16.07–38.46), INJ080 7.14%, INJ020 6.25%, INJ060 2.63% and INJ010 2.62%. Under the reported-total denominator, the 2014 D_GE4 top three medians were 40.02% (INJ010), 24.42% (INJ030) and 15.12% (INJ020), and the 2014 FAT top three were 24.69% (INJ120), 23.93% (INJ050) and 5.56% (INJ080) (Table 2B).

### 3.3 Within-country-year FAT minus D_GE4 differences

Table 3 and Figure 3 show the within-country-year difference between the FAT and D_GE4 shares. In 2024 (20 paired country-years), the pre-specified P1, the FAT minus D_GE4 difference in the multiple-injury share, was +44.75 percentage points (Q1 18.67; Q3 54.46; bootstrap 95% CI 24.89–52.71; higher in 17 pairs, lower in 1 and equal in 2; lowest -0.20 in MT, highest +98.25 in CY). The difference was significant by the Wilcoxon test (p = 0.0002; BH q = 0.0006), the sign-flip permutation test (p = 0.0001 for the mean; p = 0.0013 for the median) and the sign test (p = 0.0001). P2, concussion and internal injuries, was +19.96 points (Q1 12.00; Q3 25.79; CI 15.84–25.78; 18 positive and 2 negative; p = 0.0002; q = 0.0006). P3, wounds and superficial injuries, was -38.73 points (Q1 -44.94; Q3 -25.27; CI -44.20 to -26.62; 1 positive and 19 negative; p = 0.0001; q = 0.0006). Dislocations, sprains and strains differed by -20.88 points (CI -27.67 to -18.32; 1 positive, 19 negative; q = 0.0006) and bone fractures by -16.37 points (CI -20.95 to -6.84; 3 positive, 17 negative; q = 0.0034). Drowning and asphyxiation differed by +4.86 points (CI 0.00–6.24; 13 positive, 3 negative, 4 equal; q = 0.0031). Shocks and related effects differed by +1.94 points (CI -0.13 to 3.43; p = 0.0429; q = 0.0644). The remaining types had median differences of -1.12 to 0.00 points. With the reported total as denominator, the 2024 paired differences were +38.76 points for INJ120 (CI 17.07–50.12; 17 positive, 1 negative, 2 equal; q = 0.0008), +18.36 for INJ050 (CI 12.90–23.51; 18 positive, 2 negative; q = 0.0009) and -38.51 for INJ010 (CI -43.56 to -27.13; 1 positive, 19 negative; q = 0.0006) (Table 3B).

In 2014 (25 paired country-years), S1 showed the same direction for all three pre-specified types: INJ120 +38.34 points (Q1 21.16; Q3 47.48; CI 21.38–42.20; 21 positive, 1 negative, 3 equal; p < 0.0001), INJ050 +24.70 points (Q1 13.15; Q3 32.52; CI 14.07–32.25; 23 positive, 2 negative; p < 0.0001) and INJ010 -38.05 points (Q1 -42.88; Q3 -24.97; CI -41.84 to -26.35; 1 positive, 24 negative; p < 0.0001). In 2014, INJ030 differed by -22.01 points, INJ020 by -11.09 and INJ080 by +7.14 points. With the reported total as denominator, the 2014 paired differences were +24.27 points for INJ120 (CI 21.38–38.39), +21.39 for INJ050 (CI 11.47–27.91) and -32.60 for INJ010 (CI -41.16 to -24.53).

Restricting the 2024 FAT main sample to country-years with at least 20 fatal accidents (15 pairs) gave paired differences of +46.44 points for INJ120, +19.19 for INJ050 and -33.28 for INJ010; with at least 10 fatal accidents (17 pairs) the values were +46.44, +20.72 and -38.12 points. In 2014 the corresponding values were +38.34, +28.28 and -34.86 points with at least 20 fatal accidents (21 pairs) and +39.74, +26.49 and -36.45 points with at least 10 fatal accidents (22 pairs).

### 3.4 Changes between 2014 and 2024

Table 4 shows the within-country paired change from 2014 to 2024 in the unrestricted common panel, and Table 4B shows the primary restricted trend sample that excludes countries whose 2014 record carried a break-in-series flag (23 countries for D_GE4 and 17 for FAT; the 2014 to 2024 restricted-sample figures were added after the Gate B review). For D_GE4 in the restricted trend sample (n = 23), the median change was +2.65 percentage points for the wound share (INJ010; 16 increases, 7 decreases; bootstrap 95% CI 0.33–4.73; Wilcoxon p = 0.0516; BH q = 0.2064), +0.13 points for multiple injuries (INJ120; 13 increases, 8 decreases; CI -0.07 to 0.33; p = 0.3219; q = 0.5355), -0.29 points for concussion and internal injuries (INJ050; 7 increases, 16 decreases; CI -1.07 to -0.02; p = 0.1070; q = 0.3210), -0.60 points for dislocations and sprains (p = 0.6265; q = 0.7518) and +0.01 points for bone fractures (q = 0.5721). No category had q < 0.05; the categories with unadjusted p below 0.05 were amputations (-0.19 points; p = 0.0480; q = 0.2064) and burns (-0.20 points; p = 0.0186; q = 0.2064).

For FAT in the restricted trend sample (n = 17), the median change was +6.48 percentage points for the multiple-injury share (INJ120; 11 increases, 4 decreases, 2 unchanged; CI 0.00–21.37; p = 0.0409; q = 0.1636), +1.17 points for the wound share (INJ010; 13 increases, 2 decreases, 2 unchanged; CI 0.03–3.10; p = 0.0268; q = 0.1636) and -3.35 points for the concussion and internal injury share (INJ050; 7 increases, 10 decreases; CI -9.94 to 3.88; p = 0.2011; q = 0.4826), with drowning and asphyxiation at -1.11 points (p = 0.0356; q = 0.1636). Under the reported-total denominator the restricted-sample changes were +2.94 (INJ010), -0.20 (INJ050) and +0.13 (INJ120) points for D_GE4 and +1.15, -2.70 and +5.16 points for FAT. In the unrestricted common panel (Table 4), for D_GE4 (27 countries) the median change in the wound share was +2.06 points (17 increases, 10 decreases; CI -1.03 to 3.41; p = 0.1184; q = 0.2950), with INJ050 -0.66 (8 increases, 19 decreases; p = 0.1075; q = 0.2950) and INJ120 +0.22 (CI 0.00–0.42; p = 0.1229; q = 0.2950); for FAT (19 countries), INJ120 changed by +5.97 points (12 increases, 4 decreases, 3 unchanged; CI 0.00–15.12; p = 0.0340; q = 0.2040), INJ010 by +1.17 (14 increases, 3 decreases, 2 unchanged; CI 0.03–3.10; p = 0.0552; q = 0.2208) and INJ050 by -3.18 (8 increases, 11 decreases; p = 0.2684; q = 0.5326). After Benjamini–Hochberg adjustment no category had q < 0.05 in either trend sample or severity category, and all 2014 to 2024 changes are reported descriptively only; the comparison is not interpreted as a temporal trend because of the break-in-series flags, the missing 2024 United Kingdom data and the change in reporting completeness over the period.

### 3.5 Sector-level D_GE4 composition and leading injury types

Table 5 and Figure 4 show the 2024 D_GE4 composition by NACE one-digit section (row-level main filter; n = 13 to 28 countries). All 21 sections had at least 13 countries (T 13, U 14; the other sections 26 to 28). Wounds and superficial injuries (INJ010) were the leading type in 16 sections; among these sections, the observed country-median share was largest in C (manufacturing) 46.45%, G (wholesale and retail trade) 45.62%, I (accommodation and food service) 43.84% and U 42.39%, and smallest in S (other services) 29.84% and J (information and communication) 30.77%. These extremes are descriptive observations, and no formal between-section comparison was performed. Dislocations, sprains and strains (INJ030) were the leading type in five sections: R (arts and recreation) 39.52%, O (public administration) 37.42%, T (household activities) 36.63%, Q (health and social work) 34.03% and P (education) 31.83%.

Six sections had a gap below 5 percentage points between the top two types and were therefore treated as tied: D (INJ010 33.33% versus INJ030 28.57%; gap 4.76 points), H (32.79% versus 30.12%; 2.67), J (30.77% versus 28.52%; 2.25), K (32.60% versus 28.30%; 4.30), Q (INJ030 34.03% versus INJ010 29.72%; 4.31) and S (29.84% versus 29.39%; 0.45). In the valid sample without the unspecified-share threshold, the leading type changed for H, J and S (INJ030 leading), and the tied sections were D, H, J, K, P and S. Burns, scalds and frostbite (INJ060) had the largest observed country medians in I (10.99%) and D (4.04%); concussion and internal injuries (INJ050) had the largest observed country medians in P (4.07%), Q (3.85%), S (3.74%), H (3.62%), A (3.10%) and R (2.90%). These values and those in the preceding paragraph are descriptive observations, and no formal between-section comparison or ranking was performed.

In 2014 (21 sections; n = 13 to 29), INJ010 led in 14 sections and INJ030 in 7 (J, K, O, P, Q, R and U); the top-two gap was below 5 points in D (4.95), H (0.32) and K (3.22). Between 2014 and 2024 the point-leading type changed from INJ030 to INJ010 in J, K and U, and from INJ010 to INJ030 in T; in J and K the 2024 gap was below 5 points (ties).

### 3.6 Sector-level FAT composition and sector paired differences

Table 6 and Figure 5 show the 2024 FAT composition and the 2024 within-country-year FAT minus D_GE4 paired differences by sector. Eleven sections met the threshold of at least 10 main-sample countries for FAT: A (n = 17), B (10), C (20), E (12), F (18), G (13), H (19), I (13), M (11), N (16) and O (15). The median fatal count in these sections was 1.0 to 13.5 (F 13.5; H 9.0; C 7.0; A, E and G 4.0; N 3.5; O 2.0; B, I and M 1.0), and the number of countries with fewer than 10 fatal accidents in the section ranged from 8/18 in F to 14/15 in O. Because of these small counts, sector-level FAT medians and paired differences are reported descriptively and no formal sector comparison or ranking is performed.

In seven of the 11 sections, multiple injuries (INJ120) had the largest median FAT share: H (transportation and storage) 58.33%, F (construction) 46.43%, G (wholesale and retail trade) 42.86%, E (water supply and waste management) 35.42%, C (manufacturing) 33.33%, N (administrative support) 25.00% and B (mining and quarrying) 16.67%. In A (agriculture, forestry and fishing) and I (accommodation and food service), concussion and internal injuries (INJ050) had the largest median shares (30.00% and 50.00%), and in M and O the median share of every type was 0.00% (n = 11 and 15). Concussion and internal injuries were also 27.78% in C and 25.00% in E; wounds and burns were 0.00% in all 11 sections. These medians rest on small fatal counts and carry wide country-level Wilson intervals (Section 3.7).

For P4 (INJ010 paired difference), all 11 sections had a negative median: A -33.57 points (n = 17; CI -41.75 to -19.30; 2 positive, 15 negative; q = 0.0210), B -30.98 (n = 10; CI -42.86 to -17.61; 1/9; q = 0.0745), C -41.29 (n = 19; CI -52.94 to -33.08; 0/19; q = 0.0006), E -31.31 (n = 12; CI -45.92 to -24.20; 1/11; q = 0.0065), F -36.42 (n = 18; CI -43.72 to -27.61; 1/17; q = 0.0007), G -34.84 (n = 13; CI -45.94 to -21.52; 1/12; q = 0.0044), H -30.49 (n = 19; CI -35.43 to -23.72; 0/19; q = 0.0006), I -43.00 (n = 12; CI -46.89 to -26.73; 1/11; q = 0.0183), M -38.05 (n = 11; CI -43.63 to -27.44; 0/11; q = 0.0052), N -31.73 (n = 16; CI -44.94 to -18.27; 1/15; q = 0.0029) and O -23.21 (n = 15; CI -43.75 to -18.56; 1/13; q = 0.0029). Because of the small fatal counts, these sector-level q values are reported for completeness and are not treated as confirmatory evidence.

For P5 (INJ120 paired difference), positive median differences with nominal q < 0.05 were found in H +57.45 points (n = 19; CI 47.64–81.93; 16 positive, 1 negative; q = 0.0037), F +45.64 (n = 18; CI 22.58–67.16; 14/0; q = 0.0037), G +42.59 (n = 13; CI 19.45–84.00; 10/1; q = 0.0121), E +34.14 (n = 12; CI 0.00–70.58; 8/2; q = 0.0206), C +33.17 (n = 19; CI 10.56–54.55; 14/2; q = 0.0037), N +22.19 (n = 16; CI 0.00–42.47; 9/4; q = 0.0206) and A +18.71 (n = 17; CI 0.00–43.43; 10/4; q = 0.0167). In B the median was +16.05 points with a confidence interval including zero (CI -0.35 to 94.74; 5/2; q = 0.0770); in O the median was 0.00 points with an interval including zero (CI -0.50 to 65.70; 7/5; q = 0.0770); and in I and M the median was 0.00 or -0.34 points with intervals including zero (q = 0.4117 and 0.8590). In A, the second-highest median type was INJ120 at 22.22% after INJ050 at 30.00%. Sector-level fatal contrasts are reported descriptively given the small counts described above.

### 3.7 Between-country dispersion and fatal-count uncertainty

Table 7 and Figure 2 summarise the between-country dispersion. In 2024 D_GE4 (n = 28), the interquartile range was largest for INJ010 (15.53 points) and INJ030 (15.09 points), with country ranges of 51.46 points for INJ010 (11.23% in NL to 62.68% in MT) and 36.64 points for INJ030 (11.10% in RO to 47.73% in IE); INJ050 ranged from 0.13% (MT) to 38.42% (DE) and INJ110 from 0.00% (CY) to 34.38% (NL). In 2024 FAT (n = 20), the interquartile range was 38.03 points for INJ120 and 9.68 points for INJ050; INJ120 ranged from 0.00% (DE) to 100.00% (CY) and INJ050 from 0.00% (CY) to 75.00% (MT).

The median of the country-level Wilson 95% intervals in the 2024 FAT main sample was 28.10% to 64.23% for INJ120 (n = 20 countries), 14.08% to 44.10% for INJ050 and 1.02% to 21.21% for INJ010 (Table 7 Panel C), showing the width of the interval around small national fatal counts. In 2014 D_GE4, the interquartile range for INJ010 was 16.35 points and the country range 44.34 points (13.51% in NL to 57.85% in SI); in 2014 FAT the range for INJ120 was 73.24 points (0.00% in DE to 73.24% in CZ).

### 3.8 Sensitivity analyses

Table 8 summarises the sensitivity analyses. Under the alternative denominators, the 2024 paired differences remained of similar size: for s13, +39.15 points for INJ120, +19.04 for INJ050 and -38.32 for INJ010; for TOTAL, +38.76, +18.36 and -38.51 points. In 2014 the corresponding values were +29.30, +22.90 and -32.99 points (s13) and +24.27, +21.39 and -32.60 points (TOTAL). Composition medians changed by less than 3 percentage points for D_GE4 and by up to 9 percentage points under s13 and up to 14 percentage points under TOTAL for 2014 FAT INJ120 (s12 38.46%, s13 29.41%, TOTAL 24.69%).

With unspecified-share thresholds of 10% and 5%, the 2024 main samples comprised 26 and 19 countries (10%) and 25 and 14 countries (5%) for D_GE4 and FAT, and the 2024 P1/P2/P3 paired differences were +43.06, +20.72 and -38.12 points (10%) and +46.65, +18.96 and -32.92 points (5%); in 2014 the corresponding values were +23.73, +28.69 and -30.05 points (10%) and +21.38, +28.28 and -29.90 points (5%).

Excluding the 2014 break-flagged countries (BE, EL, FR, NL, NO) gave 2014 main samples of 24 countries for D_GE4 (INJ010 median 41.37%, INJ050 3.71%) and 22 for FAT (INJ120 41.15%, INJ050 28.37%); the 2014 paired differences were +39.76, +24.61 and -39.76 points (22 pairs), and the 2014 to 2024 changes in the D_GE4 sample (23 pairs) were +2.65 (INJ010), -0.29 (INJ050) and +0.13 (INJ120) points, with FAT changes (17 pairs) of +1.17, -3.35 and +6.48 points.

In the fixed panels of countries in the main sample in both years (27 for D_GE4, 19 for FAT), the 2024 D_GE4 medians were 41.86% (INJ010), 2.79% (INJ050) and 1.49% (INJ120), and the 2024 FAT medians were 3.45%, 25.00% and 43.59%. Leaving out one country at a time gave 2024 paired-difference ranges of +43.06 to +46.44 points for INJ120, +19.19 to +20.72 for INJ050 and -39.35 to -38.12 for INJ010; the 2014 ranges were +37.32 to +38.36, +24.61 to +26.49 and -38.77 to -36.45 points. Excluding DE, IS and IT gave 2024 D_GE4 n = 25 (INJ010 median 41.86%) and FAT n = 18 (INJ120 47.47%); the 2024 paired differences were +46.61, +19.96 and -39.46 points (18 pairs).

The sector filter comparison (sector-row main filter versus country-year main filter) produced maximum absolute differences in median shares of 2.86 points for INJ010 and 0.06 points for INJ120 in D_GE4 (no change in leading type), and 0.00 and 16.67 points in FAT (leading type changed in B, N and O). The pooled 2014 and 2024 sector FAT profile gave INJ120 as the leading type in 3 of the 11 sections and INJ050 in 8; the pooled INJ120 share ranged from 14.44% to 44.23%. The count-weighted mean 2024 paired differences were +37.68 points for INJ120 (bootstrap 95% CI 18.69–54.39), +20.36 for INJ050 (15.42–24.78) and -33.12 for INJ010 (-39.89 to -27.20); the count-weighted 2014 values were +30.00, +20.51 and -31.68 points. Count-weighted changes were -1.41 (INJ010), +2.62 (INJ050) and +0.17 (INJ120) points for D_GE4, and +1.61, -2.37 and +5.79 points for FAT.

The EU27_2020 aggregate with the same 12-type denominator had, in 2024, shares of 30.71% for INJ010, 27.61% for INJ030, 21.31% for INJ050 and 1.01% for INJ120 in D_GE4, and 8.35%, 0.83%, 28.65% and 32.83% in FAT; the corresponding main-sample country medians differed from the EU27 aggregate by +11.09, -18.45 and +0.48 points (D_GE4: INJ010, INJ050, INJ120) and -5.01, -3.97 and +12.30 points (FAT). In 2014 the EU27 shares were 32.18% (INJ010), 28.67% (INJ030), 19.92% (INJ050) and 0.83% (INJ120) for D_GE4, and 6.80%, 0.77%, 30.13% and 29.19% for FAT. The EU27_2020 aggregate is a population-weighted total of the reporting countries rather than a country-level observation and is not an analysis unit of the country-level design; it is therefore reported as an external same-denominator benchmark (Table 8, S11) beside the country-level main tables rather than as a co-equal main-table row.

---

## 4. Discussion

This descriptive ecological analysis of Eurostat ESAW data for 31 European countries in 2014 and 2024 found that the injury type composition of recorded occupational accidents differed by severity. With the 12 classified injury types as denominator, wounds and superficial injuries accounted for the largest share of recorded non-fatal accidents with more than three days of absence in 2024 (median 41.81%; 39.93% with the reported-total denominator), whereas multiple injuries (45.13%; 41.25%) and concussion and internal injuries (24.68%; 22.59%) accounted for the largest shares of fatal accidents. Within the same country-year, the fatal multiple-injury share exceeded the non-fatal share by a median of 44.75 percentage points with the 12-type denominator (38.76 points with the reported-total denominator), the concussion and internal injury share exceeded it by 19.96 (18.36) points, and the wound share was 38.73 (38.51) points lower (20 paired countries, p < 0.001). Similar differences were present in 2014 with both denominators (+38.34, +24.70 and -38.05 points; +24.27, +21.39 and -32.60 points; 25 pairs). Among the 11 sectors with at least 10 countries, the INJ010 paired difference was negative in all 11 and the INJ120 paired difference was positive with nominal q < 0.05 in seven (descriptive); these sector estimates rest on small fatal counts and are not interpreted as confirmatory evidence.

The contrast between fatal and non-fatal injury profiles is the central finding. Multiple injuries, concussion and internal injuries are consistent with high-energy events such as falls, transport incidents or being struck by objects, and their concentration among fatal accidents is consistent with the literature on fatal and non-fatal accident causation (Salminen et al., 1992) and on major-hazard outcomes and causes (Bellamy, 2015). Studies of hospital-based occupational injury data show that multiple injuries are associated with specific sectors and determinants (Aydoğan et al., 2026), and analyses of multiple fatal accidents in Italy highlight the role of specific event patterns (Manni et al., 2026). Wounds and superficial injuries, and dislocations and sprains, accounted for the majority of recorded non-fatal accidents; these injuries typically arise from lower-energy contacts, overexertion and slips or trips, in line with the sector-level composition found here. These estimates describe the composition of recorded accidents and do not estimate the risk per worker or the probability that an accident is fatal, because the counts lack an employment denominator and fatal and non-fatal cases follow different recording criteria. They extend the EU-level statement of the official statistics product (Eurostat, 2025) by adding the country-level distribution and the within-country paired contrast, with the reported-total denominator reported alongside as a check on the effect of the unspecified share. The reported-total denominator places the other and unspecified categories in the denominator and lowers every share, most clearly for fatal accidents where the unspecified share is higher (for example, the 2014 fatal INJ120 median falls from 38.46% to 24.69%); the direction and significance of the paired differences were unchanged, but the level of each share must be read together with its denominator. The analysis did not include the ESAW event variables (deviation, contact mode, working environment) or chemical and process-safety exposure variables; linking injury type profiles to those variables requires the corresponding tables and is left to future work.

At sector level, the injury type composition varied with the activity. In non-fatal accidents, wounds had the largest median share in 16 sections (for example 46.45% in manufacturing, 45.62% in wholesale and retail trade and 29.84% in other services), while dislocations, sprains and strains had the largest median share in five sections (for example 37.42% in public administration, 39.52% in arts and recreation, 34.03% in health and social work, 31.83% in education and 36.63% in household activities). Burns and scalds were elevated in accommodation and food service (10.99%) and electricity (4.04%). Several sections had small differences between the top two types and were treated as ties; for three of them (H, J and S) the point-leading type changed when the unspecified-share threshold was not applied, which shows how sensitive leading-type labels can be to reporting completeness. No formal sector comparison or ranking was performed, and sector medians carry no interval for between-sector differences. For fatal accidents, multiple injuries had the largest median share in seven of the 11 sections with at least 10 countries (for example 58.33% in transportation and storage, 46.43% in construction and 42.86% in wholesale and retail trade); however, sector fatal counts were small (median 1 to 13.5 fatal accidents per country-year-sector and 8 of 18 to 14 of 15 countries with fewer than 10 fatal accidents in a section) and the sector FAT estimates are unstable. The within-country paired differences by sector were consistent for INJ010 (negative in all 11 sections) but less uniform for INJ120 (zero or near-zero in accommodation, professional activities and public administration), which may reflect differences in event patterns or in coding practice. These estimates are descriptive and do not isolate mechanisms.

Between 2014 and 2024, the national composition changed little. In the primary restricted trend sample (countries without a 2014 break-in-series flag and in the main sample in both years; 23 countries for D_GE4 and 17 for FAT), no injury type had a Benjamini–Hochberg q below 0.05: the median wound share among D_GE4 accidents changed by +2.65 percentage points (16 countries increasing, 7 decreasing; q = 0.2064), the D_GE4 multiple-injury share by +0.13 points and the D_GE4 concussion and internal injury share by -0.29 points, while the fatal changes were +6.48 points for multiple injuries (INJ120), -3.35 for concussion and internal injuries (INJ050) and +1.17 for wounds (INJ010) (all q > 0.16). Under the reported-total denominator the restricted-sample changes were +2.94/-0.20/+0.13 points (INJ010/INJ050/INJ120) for D_GE4 and +1.15/-2.70/+5.16 points for FAT. The unrestricted common panel gave similar estimates (+2.06, -0.66 and +0.22 points for D_GE4; +5.97, -3.18 and +1.17 points for FAT), and the categories with unadjusted p below 0.05 there (burns and amputations in D_GE4) did not have q below 0.05. Several features of the data caution against a substantive interpretation of any change: the country set changed (the United Kingdom has no 2024 data), 2014 carried break-in-series flags in five countries, and reporting completeness improved for some countries. The 2014 to 2024 changes are therefore reported descriptively only, and no temporal trend is claimed.

Reporting completeness is part of the measurement result. The unspecified injury type share was markedly higher for fatal than for non-fatal accidents: in 2024 its median was 4.03% for FAT versus 1.13% for D_GE4, and it exceeded 20% in eight of the 28 valid FAT country-years, including IE (all fatal accidents recorded as no information) and LU (all recorded as other). Using the official reported total as the denominator or a four-category denominator would put this unspecified share into the denominator and lower the estimated shares (for example, the 2014 FAT INJ120 median falls from 38.46% to 24.69% under the TOTAL denominator), and treating zero counts in all-unspecified country-years as true zeros would bias country medians downward. The main analysis therefore used the 12-type sum as the main denominator, with the reported total reported alongside as a co-primary denominator, and restricted the main sample to an unspecified share of at most 20%, with thresholds of 10% and 5% examined in sensitivity analyses; paired differences were stable across denominators and thresholds. Reporting quality was handled only by this threshold and the 10% and 5% sensitivity thresholds; reporting differences below the threshold, differences in coding practice and changes in national recording systems were not modelled, so residual bias in the country medians cannot be excluded. The EU27 aggregate cannot be compared directly with country medians: its INJ010 share in 2024 D_GE4 was 30.71% versus a country median of 41.81%, reflecting population weighting and the country composition of the reporting pool.

For safety engineering and occupational safety management, the results point to three uses of injury type statistics. First, injury type composition complements event-based variables (deviation, contact mode, working environment) and body-part variables: the higher fatal shares of multiple injuries and concussion and internal injuries and the lower fatal share of wounds describe which types of harm are over-represented among recorded fatal accidents, without identifying causes or assigning priority to events. Second, sector-specific profiles provide a benchmark for comparing national and sector accident data, for example burns in accommodation and electricity or dislocations and sprains in public administration and health. Third, the reporting completeness indicators (unspecified share, coverage ratio, break flags) should accompany any use of these shares for target setting or trend monitoring, because excluding them changes country medians, sector rankings and temporal comparisons. This fits the broader call for evidence-based accident prevention (Wang et al., 2022) and for explicit causal models when accidents are used for prevention (Fu et al., 2020); accident frequency models (Attwood et al., 2006) also require the same alignment of denominators and reporting quality. Linking injury type composition to process-safety variables such as chemical exposure, loss of containment or major-hazard scenarios was outside the scope of this aggregate table and requires linked accident records.

These results were derived from the European ESAW framework, and their transferability to China requires caution. Work-safety accident statistics and occupational injury reporting in China are organised under legal, administrative and classification rules that differ from ESAW, with different injury-type categories, reporting thresholds and sector coverage, so the shares reported here cannot be treated as estimates for Chinese workplaces. An industry-by-injury-type cross-tabulation comparable to hsw_n2_07, with an explicit unspecified category, was not identified for China in this study. Application to China would first require mapping the national injury classification onto the 12 ESAW categories and aligning the reporting denominator and the exclusion rules. The transferable elements are procedural: stating the denominator explicitly, reporting the unspecified share and the excluded units, separating true zeros from non-reporting, and making severity contrasts within the same reporting unit. Applied to Chinese accident statistics, these elements would make injury-type composition comparable across sectors and over time once the classification and denominator rules are fixed.

This study has several limitations. It is an ecological analysis of published aggregate statistics and cannot estimate individual-level risk, occupational exposure or causal effects. Shares describe the composition of recorded accidents within the stated denominator, not incidence or risk, because counts have no employment denominator and fatal and non-fatal definitions differ (death within one year versus more than three calendar days of absence). The 12-type shares and the reported-total shares are not interchangeable: the reported-total denominator includes the other and unspecified categories and lowers the level of every share, most clearly for fatal accidents, and comparisons across studies should match denominators. The injury type variable contains 12 classified categories plus other and no information, and the specification of 'multiple injuries' may be coded differently across countries; the reliability of ESAW variable coding has been questioned (Molinero-Ruiz et al., 2015). The main sample excludes country-years with more than 20% unspecified type shares; reporting quality was treated only by this threshold and by the 10% and 5% sensitivity thresholds and was not modelled, so residual bias from reporting differences below the threshold cannot be excluded. The FAT main sample includes only 20 countries in 2024, and sector FAT estimates rest on small counts (median 1 to 13.5 fatal accidents per country-year-sector; up to 14 of 15 countries with fewer than 10 fatal accidents in a section) and on 11 sections; no formal sector comparison or ranking was performed. The 2014 baseline carries break-in-series flags in five countries, the United Kingdom has no 2024 data, and the country set and reporting practice changed over the period; the primary trend analysis therefore excluded the break-flagged countries and is reported descriptively only. The analysis was not publicly registered; the dated analysis plan is provided as supplementary material. No information on reporting-system quality, employment structure, exposure or accident mechanism was included, and no causal interpretation is made.

---

## 5. Conclusions

Across 31 European countries in 2014 and 2024, the injury type composition of recorded occupational accidents differed by severity on both denominators: with the 12 classified injury types as denominator, non-fatal accidents with more than three days of absence were dominated by wounds and superficial injuries (median 41.81% in 2024; 39.93% with the reported-total denominator), whereas fatal accidents were dominated by multiple injuries (45.13%; 41.25%) and concussion and internal injuries (24.68%; 22.59%). Within the same country-year, fatal accidents had a higher multiple-injury share by a median of 44.75 percentage points (38.76 with the reported-total denominator) and a lower wound share by 38.73 (38.51) points in 2024, with the same direction in 2014 on both denominators and across 11 sectors for the wound share. Sector profiles differed, with wounds leading the median in 16 of 21 sections and dislocations, sprains and strains in five; fatal sector estimates rested on small counts and were not interpreted. Between 2014 and 2024 no injury type changed significantly after multiplicity adjustment in the trend sample excluding break-flagged countries. Comparisons of injury type composition should report the denominator, the unspecified share, excluded country-years, small fatal counts and break-in-series flags.

---

## Declarations

**Ethics statement:** Not applicable; the study used published aggregate statistics without individual-level data. [To be confirmed at submission]

**Consent for publication:** Not applicable.

**Data availability:** Eurostat ESAW data are available from https://ec.europa.eu/eurostat/databrowser/ (table hsw_n2_07; DOI 10.2908/HSW_N2_07). Derived data, analysis scripts, result files, figure source data and the supplementary tables will be deposited in a public repository [repository link to be added; to be confirmed at submission].

**Code availability:** [public repository link to be added; to be confirmed at submission].

**Declaration of competing interest:** [To be confirmed at submission; the Elsevier declarations tool will be completed at submission.]

**Funding:** This research did not receive any specific grant from funding agencies in the public, commercial, or not-for-profit sectors. [To be confirmed at submission]

**CRediT authorship contribution statement:** [To be completed at submission]

**Acknowledgements:** [To be completed at submission]

**Declaration of generative AI and AI-assisted technologies in the manuscript preparation process:** [To be completed at submission]

**Reporting guideline:** The study is reported in line with the STROBE statement for cross-sectional studies (von Elm et al., 2007); the completed checklist is provided as a supplement.

---

## References

- Attwood, D., Khan, F., Veitch, B., 2006. Can we predict occupational accident frequency? Process Saf. Environ. Prot. 84 (3), 208–221. https://doi.org/10.1205/psep.05113
- Aydoğan, H.C., Ünat Öztürk, Z., Yaşar Teke, H., 2026. Occupational injury patterns in a hospital-based cross-sectional study in Türkiye: sectoral characteristics, injury profiles, and determinants of multiple injuries (2019–2023). Arch. Public Health 84 (1), 227. https://doi.org/10.1186/s13690-026-02121-9
- Bellamy, L.J., 2015. Exploring the relationship between major hazard, fatal and non-fatal accidents through outcomes and causes. Saf. Sci. 71, 93–103. https://doi.org/10.1016/j.ssci.2014.02.009
- Castaldo, A., Germani, A.R., Marrocco, A., Forti, M., Salustri, A., 2023. Drivers and frictions of workplace accidents: an empirical investigation of cross-country European heterogeneity. Appl. Econ. 56 (24), 2931–2946. https://doi.org/10.1080/00036846.2023.2203458
- Coelho, D.A., 2017. European countries social and working conditions association with fatal and non-fatal occupational accidents, in: Advances in Safety Management and Human Factors. Springer, pp. 86–98. https://doi.org/10.1007/978-3-319-60525-8_10
- European Commission, Eurostat, 2013. European Statistics on Accidents at Work (ESAW): summary methodology. Publications Office of the European Union, Luxembourg. https://doi.org/10.2785/40882
- Eurostat, 2022. Accidents at work by NACE Rev. 2 activity and type of injury (hsw_n2_07) [dataset]. https://doi.org/10.2908/HSW_N2_07
- Eurostat, 2025. Accidents at work – statistics on causes and circumstances. Statistics Explained. https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Accidents_at_work_-_statistics_on_causes_and_circumstances (accessed 25 December 2026).
- Fu, G., Xie, X., Jia, Q., Li, Z., Chen, P., Ge, Y., 2020. The development history of accident causation models in the past 100 years: 24Model, a more modern accident causation model. Process Saf. Environ. Prot. 134, 47–82. https://doi.org/10.1016/j.psep.2019.11.027
- Isik, V., 2026. Fatal occupational injuries in cross-national perspective: panel evidence from 46 countries, 2008–2024. Saf. Health Work 17 (4), 521–529. https://doi.org/10.1016/j.shaw.2026.08.006
- Jacinto, C., Guedes Soares, C., 2008. The added value of the new ESAW/Eurostat variables in accident analysis in the mining and quarrying industry. J. Safety Res. 39 (6), 631–644. https://doi.org/10.1016/j.jsr.2008.10.009
- Kreshpaj, B., Bodin, T., Wegman, D.H., Matilla-Santander, N., Burström, B., Kjellberg, K., Davis, L., Hemmingsson, T., Jonsson, J., Håkansta, C., Orellana, C., 2021. Under-reporting of non-fatal occupational injuries among precarious and non-precarious workers in Sweden. Occup. Environ. Med. 79 (1), 3–9. https://doi.org/10.1136/oemed-2021-107856
- Manni, V., Campo, G., Guglielmi, A., 2026. Multiple fatal accidents at work in Italy: how they occur and causal factors for identifying specific prevention measures. Med. Lav. 117 (3), 18027. https://doi.org/10.23749/mdl.2026.18027
- Merisalu, E., Leppälä, J., Jakob, M., Rautiainen, R.H., 2019. Variation in Eurostat and national statistics of accidents in agriculture. Agron. Res. 17 (5), 1969–1983. https://doi.org/10.15159/ar.19.190
- Mitrevska, C., Joleska Bureska, L., Gruevska, N., Zikovska, S., 2023. Statistical indicators for accidents at work in construction sector according to the part of body injured and types of injuries. Facta Univ. Ser. Work. Living Environ. Prot. 011. https://doi.org/10.22190/fuwlep2301011m
- Molinero-Ruiz, E., Pitarque, S., Fondevila-McDonald, Y., Martín-Bustamante, M., 2015. How reliable and valid is the coding of the variables of the European Statistics on Accidents at Work (ESAW)? A need to improve preventive public policies. Saf. Sci. 79, 72–79. https://doi.org/10.1016/j.ssci.2015.05.005
- Salminen, S., Saari, J., Saarela, K.L., Räsänen, T., 1992. Fatal and non-fatal occupational accidents: identical versus differential causation. Saf. Sci. 15 (2), 109–118. https://doi.org/10.1016/0925-7535(92)90011-N
- Takala, J., Hämäläinen, P., Sauni, R., Nygård, C.-H., Gagliardi, D., Neupane, S., 2023. Global-, regional- and country-level estimates of the work-related burden of diseases and accidents in 2019. Scand. J. Work Environ. Health 50 (2), 73–82. https://doi.org/10.5271/sjweh.4132
- von Elm, E., Altman, D.G., Egger, M., Pocock, S.J., Gøtzsche, P.C., Vandenbroucke, J.P., 2007. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. Lancet 370 (9596), 1453–1457. https://doi.org/10.1016/S0140-6736(07)61602-X
- Wang, B., Zhu, Y., Li, D., Wu, C., 2022. Evidence-based accident prevention and its application to hazardous chemical storage accident prevention. Process Saf. Environ. Prot. 160, 274–285. https://doi.org/10.1016/j.psep.2022.02.020

---

## Tables

### Table 1. Sample flow, exclusions and reporting completeness, by year and severity (Eurostat ESAW hsw_n2_07; 31 countries, 2014 and 2024)

Panel A. Country-level sample counts

| Year | Severity | Has data | Valid | Main (UNK ≤20%) | UNK ≤10% | UNK ≤5% | FAT ≥20 | FAT ≥10 |
|---|---|---|---|---|---|---|---|---|
| 2014 | D_GE4 | 31 | 31 | 28 | 27 | 25 | – | – |
| 2014 | FAT | 31 | 31 | 25 | 18 | 16 | 21 | 22 |
| 2024 | D_GE4 | 30 | 30 | 28 | 26 | 25 | – | – |
| 2024 | FAT | 30 | 28 | 20 | 19 | 14 | 15 | 17 |

Panel B. Country sets, 2014 and 2024

| Year | Severity | Main sample (n) | Main sample countries | Excluded from main (UNK >20%) | Invalid country-years (12-type sum = 0) |
|---|---|---|---|---|---|
| 2014 | D_GE4 | 28 | AT, BE, BG, CY, CZ, DE, DK, EE, EL, ES, FI, FR, HR, HU, IE, IS, IT, LT, LU, LV, MT, NL, PL, PT, RO, SI, SK, UK | CH, NO, SE | None |
| 2014 | FAT | 25 | AT, BE, BG, CY, CZ, DE, EE, EL, ES, FI, HR, HU, IE, IS, IT, LT, LV, MT, NL, PL, PT, RO, SI, SK, UK | CH, DK, FR, LU, NO, SE | None |
| 2024 | D_GE4 | 28 | AT, BE, BG, CY, CZ, DE, DK, EE, EL, ES, FI, FR, HR, HU, IE, IS, IT, LT, LU, LV, MT, NL, PL, PT, RO, SE, SI, SK | CH, NO | None |
| 2024 | FAT | 20 | AT, BG, CY, DE, EE, EL, ES, FI, HU, IS, LT, LV, MT, NL, PL, PT, RO, SE, SI, SK | BE, CH, CZ, DK, FR, HR, IT, NO | IE (29 fatal accidents, all UNK); LU (4 fatal accidents, all OTH) |

Panel C. Reporting completeness in valid country-years

| Year | Severity | Valid n | UNK median | UNK Q1–Q3 | Maximum UNK (country) | UNK >10% n | UNK >20% n |
|---|---|---|---|---|---|---|---|
| 2014 | D_GE4 | 31 | 1.21% | 0.20%–3.14% | 95.20% (CH) | 4 | 3 |
| 2014 | FAT | 31 | 4.56% | 0.00%–17.80% | 57.05% (FR) | 13 | 6 |
| 2024 | D_GE4 | 30 | 1.13% | 0.12%–3.06% | 95.21% (CH) | 4 | 2 |
| 2024 | FAT | 28 | 4.03% | 0.00%–25.00% | 74.10% (FR) | 9 | 8 |

Note. Valid = reported total > 0 and 12-type sum > 0. Main sample = valid country-year with unspecified (UNK) share of the reported total ≤ 0.20. UNK = no information on the type of injury. FAT ≥20 and FAT ≥10 = main FAT country-years with reported total of at least 20 and at least 10 fatal accidents. In 2014 the United Kingdom is included in the main samples; the United Kingdom has no 2024 rows. A break-in-series flag (b) was present in 2014 for BE, EL, FR, NL and NO in all cells and in no 2024 cell.

### Table 2. Injury type composition in the national main samples, 2024 and 2014 (median share, %, of the 12 classified injury types)

Panel A. 2024 D_GE4 (n = 28 countries)

| Injury type | n | Median | Q1–Q3 | Bootstrap 95% CI | Lowest country | Highest country |
|---|---|---|---|---|---|---|
| INJ010 | 28 | 41.81 | 31.20–46.73 | 34.29–45.48 | 11.23 (NL) | 62.68 (MT) |
| INJ030 | 28 | 25.40 | 19.91–35.00 | 21.02–34.42 | 11.10 (RO) | 47.73 (IE) |
| INJ020 | 28 | 18.16 | 12.70–24.08 | 14.18–22.62 | 3.15 (MT) | 40.57 (BG) |
| INJ050 | 28 | 2.87 | 1.40–6.37 | 1.95–5.45 | 0.13 (MT) | 38.42 (DE) |
| INJ060 | 28 | 2.13 | 1.72–2.59 | 1.85–2.52 | 0.00 (IT) | 4.06 (RO) |
| INJ120 | 28 | 1.49 | 0.45–1.85 | 0.58–1.85 | 0.00 (DE) | 4.46 (IS) |
| INJ040 | 28 | 0.69 | 0.41–1.06 | 0.55–0.98 | 0.13 (MT) | 3.49 (RO) |
| INJ110 | 28 | 0.31 | 0.10–1.17 | 0.22–0.70 | 0.00 (CY) | 34.38 (NL) |
| INJ070 | 28 | 0.25 | 0.14–0.40 | 0.15–0.33 | 0.06 (LT) | 1.96 (IT) |
| INJ090 | 28 | 0.06 | 0.00–0.09 | 0.00–0.08 | 0.00 (BG) | 0.81 (DK) |
| INJ100 | 28 | 0.03 | 0.00–0.05 | 0.02–0.05 | 0.00 (CY) | 2.49 (IT) |
| INJ080 | 28 | 0.01 | 0.00–0.03 | 0.00–0.02 | 0.00 (AT) | 0.18 (BG) |

Panel B. 2024 FAT (n = 20 countries)

| Injury type | n | Median | Q1–Q3 | Bootstrap 95% CI | Lowest country | Highest country |
|---|---|---|---|---|---|---|
| INJ120 | 20 | 45.13 | 19.12–57.14 | 26.59–55.30 | 0.00 (DE) | 100.00 (CY) |
| INJ050 | 20 | 24.68 | 20.00–29.68 | 20.34–29.12 | 0.00 (CY) | 75.00 (MT) |
| INJ020 | 20 | 6.45 | 0.00–14.71 | 0.00–14.02 | 0.00 (CY) | 27.27 (NL) |
| INJ080 | 20 | 4.90 | 0.00–6.41 | 0.00–6.33 | 0.00 (CY) | 16.13 (RO) |
| INJ010 | 20 | 3.34 | 0.75–8.33 | 1.42–7.50 | 0.00 (CY) | 40.00 (IS) |
| INJ110 | 20 | 2.24 | 0.00–4.31 | 0.00–3.87 | 0.00 (CY) | 25.00 (MT) |
| INJ060 | 20 | 0.73 | 0.00–3.45 | 0.00–3.02 | 0.00 (AT) | 13.24 (HU) |
| INJ030 | 20 | 0.00 | 0.00–0.00 | 0.00–0.00 | 0.00 (AT) | 45.45 (NL) |
| INJ040 | 20 | 0.00 | 0.00–0.75 | 0.00–0.40 | 0.00 (AT) | 3.45 (PT) |
| INJ070 | 20 | 0.00 | 0.00–0.25 | 0.00–0.25 | 0.00 (AT) | 4.55 (NL) |
| INJ090 | 20 | 0.00 | 0.00–0.00 | 0.00–0.00 | 0.00 (AT) | 6.25 (FI) |
| INJ100 | 20 | 0.00 | 0.00–0.00 | 0.00–0.00 | 0.00 (AT) | 2.94 (HU) |

Panel C. 2014 D_GE4 (n = 28 countries)

| Injury type | n | Median | Q1–Q3 | Bootstrap 95% CI | Lowest country | Highest country |
|---|---|---|---|---|---|---|
| INJ010 | 28 | 41.26 | 27.56–43.91 | 29.40–43.07 | 13.51 (NL) | 57.85 (SI) |
| INJ030 | 28 | 25.44 | 17.77–35.51 | 20.72–30.98 | 7.34 (RO) | 52.86 (IE) |
| INJ020 | 28 | 17.58 | 11.97–25.64 | 13.67–24.77 | 6.60 (FR) | 42.16 (BG) |
| INJ050 | 28 | 4.90 | 2.12–7.05 | 2.30–6.24 | 1.04 (AT) | 35.06 (DE) |
| INJ060 | 28 | 2.58 | 1.74–2.96 | 2.08–2.79 | 0.00 (IT) | 5.34 (BG) |
| INJ120 | 28 | 0.85 | 0.28–1.38 | 0.52–1.26 | 0.00 (DE) | 4.61 (RO) |
| INJ040 | 28 | 0.77 | 0.40–1.71 | 0.62–1.03 | 0.12 (MT) | 4.95 (RO) |
| INJ110 | 28 | 0.26 | 0.07–0.73 | 0.18–0.51 | 0.00 (IS) | 29.40 (NL) |
| INJ070 | 28 | 0.20 | 0.14–0.31 | 0.17–0.30 | 0.08 (UK) | 2.47 (IT) |
| INJ090 | 28 | 0.06 | 0.00–0.09 | 0.03–0.08 | 0.00 (BG) | 1.17 (DK) |
| INJ100 | 28 | 0.04 | 0.02–0.06 | 0.03–0.06 | 0.00 (EL) | 0.31 (NL) |
| INJ080 | 28 | 0.01 | 0.00–0.05 | 0.00–0.04 | 0.00 (EE) | 0.37 (CY) |

Panel D. 2014 FAT (n = 25 countries)

| Injury type | n | Median | Q1–Q3 | Bootstrap 95% CI | Lowest country | Highest country |
|---|---|---|---|---|---|---|
| INJ120 | 25 | 38.46 | 22.22–47.83 | 23.37–43.91 | 0.00 (DE) | 73.24 (CZ) |
| INJ050 | 25 | 30.08 | 15.79–39.62 | 16.07–38.46 | 0.00 (IS) | 100.00 (MT) |
| INJ020 | 25 | 6.25 | 3.33–11.11 | 3.93–9.62 | 0.00 (CY) | 39.08 (IT) |
| INJ080 | 25 | 7.14 | 3.91–11.61 | 4.18–10.53 | 0.00 (BE) | 40.00 (CY) |
| INJ010 | 25 | 2.62 | 0.81–3.85 | 1.30–3.33 | 0.00 (CY) | 25.86 (IT) |
| INJ110 | 25 | 0.00 | 0.00–3.42 | 0.00–2.99 | 0.00 (AT) | 11.54 (EL) |
| INJ060 | 25 | 2.63 | 0.00–3.85 | 0.00–3.23 | 0.00 (AT) | 10.26 (BG) |
| INJ030 | 25 | 0.00 | 0.00–0.00 | 0.00–0.00 | 0.00 (AT) | 100.00 (IS) |
| INJ040 | 25 | 0.00 | 0.00–1.07 | 0.00–0.87 | 0.00 (AT) | 14.19 (PT) |
| INJ070 | 25 | 0.00 | 0.00–1.30 | 0.00–0.80 | 0.00 (AT) | 11.11 (IT) |
| INJ090 | 25 | 0.00 | 0.00–0.00 | 0.00–0.00 | 0.00 (AT) | 3.23 (HU) |
| INJ100 | 25 | 0.00 | 0.00–0.00 | 0.00–0.00 | 0.00 (AT) | 0.43 (PL) |

Note. Shares use the sum of 12 classified injury types as denominator. Bootstrap CIs are country-cluster percentile intervals (2,000 replicates, seed 20261225). Category codes: INJ010 wounds and superficial injuries; INJ020 bone fractures; INJ030 dislocations, sprains and strains; INJ040 traumatic amputations; INJ050 concussion and internal injuries; INJ060 burns, scalds and frostbite; INJ070 poisonings and infections; INJ080 drowning and asphyxiation; INJ090 effects of sound, vibration and pressure; INJ100 effects of temperature extremes, light and radiation; INJ110 shocks, fright, violence, aggression, threat, presence; INJ120 multiple injuries.

### Table 2B. National injury type composition under the 12-type sum (s12) and the reported total (TOTAL) denominators, main samples, 2024 and 2014 (median share, %)

| Injury type | 2024 D_GE4 s12 | 2024 D_GE4 TOTAL | 2024 FAT s12 | 2024 FAT TOTAL | 2014 D_GE4 s12 | 2014 D_GE4 TOTAL | 2014 FAT s12 | 2014 FAT TOTAL |
|---|---|---|---|---|---|---|---|---|
| INJ010 | 41.81 | 39.93 | 3.34 | 3.15 | 41.26 | 40.02 | 2.62 | 2.13 |
| INJ020 | 18.16 | 17.47 | 6.45 | 5.49 | 17.58 | 15.12 | 6.25 | 4.60 |
| INJ030 | 25.40 | 24.55 | 0.00 | 0.00 | 25.44 | 24.42 | 0.00 | 0.00 |
| INJ040 | 0.69 | 0.66 | 0.00 | 0.00 | 0.77 | 0.65 | 0.00 | 0.00 |
| INJ050 | 2.87 | 2.80 | 24.68 | 22.59 | 4.90 | 4.31 | 30.08 | 23.93 |
| INJ060 | 2.13 | 2.05 | 0.73 | 0.69 | 2.58 | 2.41 | 2.63 | 1.92 |
| INJ070 | 0.25 | 0.24 | 0.00 | 0.00 | 0.20 | 0.19 | 0.00 | 0.00 |
| INJ080 | 0.01 | 0.01 | 4.90 | 4.19 | 0.01 | 0.01 | 7.14 | 5.56 |
| INJ090 | 0.06 | 0.06 | 0.00 | 0.00 | 0.06 | 0.05 | 0.00 | 0.00 |
| INJ100 | 0.03 | 0.03 | 0.00 | 0.00 | 0.04 | 0.04 | 0.00 | 0.00 |
| INJ110 | 0.31 | 0.30 | 2.24 | 2.21 | 0.26 | 0.26 | 0.00 | 0.00 |
| INJ120 | 1.49 | 1.38 | 45.13 | 41.25 | 0.85 | 0.83 | 38.46 | 24.69 |

Note. s12 = share of the sum of the 12 classified injury types. TOTAL = share of the official reported total, which includes the other specified (OTH) and no information (UNK) categories in the denominator. National main samples: 2024 D_GE4 n = 28, 2024 FAT n = 20, 2014 D_GE4 n = 28, 2014 FAT n = 25. Values are medians across countries of each country's share. Source: results_v02_addendum.json (composition_by_denominator).

### Table 3. Within-country-year FAT minus D_GE4 difference in injury type shares (percentage points), 2024 and 2014

Panel A. 2024 main paired sample

| Injury type | n pairs | Median difference (pp) | Q1–Q3 | Pos/Neg/Zero | Lowest; highest country | Bootstrap 95% CI | Wilcoxon p | Permutation p (median) | Sign test p | BH q |
|---|---|---|---|---|---|---|---|---|---|---|
| INJ120 | 20 | +44.75 | +18.67 to +54.46 | 17/1/2 | -0.20 (MT); +98.25 (CY) | +24.89 to +52.71 | 0.0002 | 0.0013 | 0.0001 | 0.0006 |
| INJ050 | 20 | +19.96 | +12.00 to +25.79 | 18/2/0 | -6.72 (SE); +74.87 (MT) | +15.84 to +25.78 | 0.0002 | 0.0015 | 0.0004 | 0.0006 |
| INJ080 | 20 | +4.86 | 0.00 to +6.25 | 13/3/4 | -0.15 (CY); +15.99 (RO) | 0.00 to +6.24 | 0.0013 | 0.0009 | 0.0213 | 0.0031 |
| INJ110 | 20 | +1.94 | -0.31 to +3.49 | 11/7/2 | -34.38 (NL); +24.53 (MT) | -0.13 to +3.43 | 0.0429 | 0.0066 | 0.4807 | 0.0644 |
| INJ100 | 20 | 0.00 | -0.04 to 0.00 | 4/10/6 | -0.45 (NL); +2.86 (HU) | -0.03 to 0.00 | 0.7776 | 0.1747 | 0.1796 | 0.7776 |
| INJ090 | 20 | -0.02 | -0.09 to 0.00 | 2/10/8 | -0.68 (PT); +6.18 (FI) | -0.07 to 0.00 | 0.2094 | 0.0377 | 0.0386 | 0.2792 |
| INJ070 | 20 | -0.15 | -0.33 to +0.11 | 6/14/0 | -0.69 (IS); +4.13 (HU) | -0.29 to +0.11 | 0.5503 | 0.2177 | 0.1153 | 0.6003 |
| INJ040 | 20 | -0.66 | -1.99 to -0.36 | 4/16/0 | -2.66 (EL); +2.64 (PT) | -1.04 to -0.39 | 0.0304 | 0.0616 | 0.0118 | 0.0521 |
| INJ060 | 20 | -1.12 | -2.27 to +1.10 | 8/12/0 | -3.09 (SK); +10.69 (HU) | -2.17 to +0.82 | 0.4330 | 0.2632 | 0.5034 | 0.5196 |
| INJ020 | 20 | -16.37 | -22.31 to -6.34 | 3/17/0 | -27.75 (BG); +16.05 (NL) | -20.95 to -6.84 | 0.0017 | 0.0013 | 0.0026 | 0.0034 |
| INJ030 | 20 | -20.88 | -35.42 to -17.59 | 1/19/0 | -42.98 (FI); +12.42 (NL) | -27.67 to -18.32 | 0.0001 | 0.0013 | <0.0001 | 0.0006 |
| INJ010 | 20 | -38.73 | -44.94 to -25.27 | 1/19/0 | -62.68 (MT); +17.93 (IS) | -44.20 to -26.62 | 0.0001 | 0.0010 | <0.0001 | 0.0006 |

Panel B. 2014 main paired sample

| Injury type | n pairs | Median difference (pp) | Q1–Q3 | Pos/Neg/Zero | Lowest; highest country | Bootstrap 95% CI | Wilcoxon p | Permutation p (median) | Sign test p | BH q |
|---|---|---|---|---|---|---|---|---|---|---|
| INJ120 | 25 | +38.34 | +21.16 to +47.48 | 21/1/3 | -0.86 (MT); +72.96 (CZ) | +21.38 to +42.20 | <0.0001 | 0.0003 | <0.0001 | <0.0001 |
| INJ050 | 25 | +24.70 | +13.15 to +32.52 | 23/2/0 | -10.93 (IS); +98.95 (MT) | +14.07 to +32.25 | <0.0001 | 0.0002 | <0.0001 | <0.0001 |
| INJ080 | 25 | +7.14 | +3.91 to +11.61 | 20/3/2 | -0.33 (NL); +39.63 (CY) | +4.06 to +10.53 | 0.0001 | 0.0002 | 0.0005 | 0.0003 |
| INJ060 | 25 | 0.00 | -2.67 to +1.43 | 12/12/1 | -4.43 (IS); +4.91 (BG) | -2.09 to +1.39 | 0.6682 | 1.0000 | 1.0000 | 0.6682 |
| INJ110 | 25 | 0.00 | -0.23 to +3.02 | 11/12/2 | -26.54 (NL); +11.24 (EL) | -0.19 to +2.47 | 0.2124 | 1.0000 | 1.0000 | 0.2549 |
| INJ100 | 25 | -0.03 | -0.06 to 0.00 | 2/19/4 | -0.31 (NL); +0.39 (PL) | -0.06 to -0.01 | 0.0096 | 0.0073 | 0.0002 | 0.0165 |
| INJ090 | 25 | -0.04 | -0.08 to 0.00 | 2/17/6 | -0.41 (NL); +3.10 (HU) | -0.06 to 0.00 | 0.0196 | 0.0080 | 0.0007 | 0.0294 |
| INJ070 | 25 | -0.12 | -0.30 to +1.09 | 10/15/0 | -1.06 (IE); +8.64 (IT) | -0.20 to +0.58 | 0.3674 | 0.6796 | 0.4244 | 0.4008 |
| INJ040 | 25 | -0.74 | -1.12 to -0.07 | 6/19/0 | -4.56 (RO); +13.84 (PT) | -0.96 to -0.12 | 0.0980 | 0.0976 | 0.0146 | 0.1307 |
| INJ020 | 25 | -11.09 | -19.89 to -5.56 | 3/22/0 | -31.05 (BG); +24.02 (IT) | -19.01 to -7.83 | 0.0007 | 0.0073 | 0.0002 | 0.0014 |
| INJ030 | 25 | -22.01 | -27.60 to -15.67 | 2/23/0 | -52.86 (IE); +64.37 (IS) | -27.22 to -16.54 | 0.0003 | 0.0020 | <0.0001 | 0.0007 |
| INJ010 | 25 | -38.05 | -42.88 to -24.97 | 1/24/0 | -57.72 (MT); +6.49 (NL) | -41.84 to -26.35 | <0.0001 | 0.0004 | <0.0001 | <0.0001 |

Note. Within-country-year difference = FAT share minus D_GE4 share, each share expressed as a percentage of the 12 classified injury types. Positive values indicate a higher share among fatal than non-fatal accidents. P1 (2024 INJ120), P2 (2024 INJ050) and P3 (2024 INJ010) are pre-specified primary outcomes; S1 is the 2014 repeat. p values are two-sided. Benjamini–Hochberg q values are computed within the 12-type family from the Wilcoxon p values. The sign-flip permutation test used 20,000 permutations (seed 20261225); the permutation p for the median is shown.

### Table 3B. Within-country-year FAT minus D_GE4 differences under the reported total (TOTAL) denominator, 2024 and 2014 (percentage points)

| Injury type | 2024 median (pp) | 2024 95% CI | 2024 positive/negative/equal | 2024 BH q | 2014 median (pp) | 2014 95% CI | 2014 positive/negative/equal | 2014 BH q |
|---|---|---|---|---|---|---|---|---|
| INJ120 | +38.76 | 17.07 to 50.12 | 17/1/2 | 0.0008 | +24.27 | 21.38 to 38.39 | 21/1/3 | <0.0001 |
| INJ050 | +18.36 | 12.90 to 23.51 | 18/2/0 | 0.0009 | +21.39 | 11.47 to 27.91 | 22/3/0 | <0.0001 |
| INJ080 | +4.14 | 0.00 to 5.95 | 13/3/4 | 0.0026 | +5.55 | 3.42 to 8.51 | 20/3/2 | 0.0002 |
| INJ110 | +1.91 | -0.13 to 3.06 | 11/7/2 | 0.0644 | 0.00 | -0.14 to 2.32 | 11/12/2 | 0.2686 |
| INJ100 | 0.00 | -0.03 to 0.00 | 4/10/6 | 0.7776 | -0.03 | -0.06 to -0.01 | 2/19/4 | 0.0165 |
| INJ090 | -0.02 | -0.06 to 0.00 | 2/10/8 | 0.2792 | -0.04 | -0.06 to 0.00 | 2/17/6 | 0.0294 |
| INJ070 | -0.14 | -0.28 to 0.11 | 6/14/0 | 0.6003 | -0.12 | -0.20 to 0.54 | 10/15/0 | 0.3914 |
| INJ040 | -0.64 | -1.04 to -0.38 | 4/16/0 | 0.0473 | -0.64 | -0.94 to -0.11 | 6/19/0 | 0.0871 |
| INJ060 | -1.06 | -2.08 to 0.77 | 8/12/0 | 0.4938 | 0.00 | -1.89 to 1.17 | 12/12/1 | 0.3914 |
| INJ020 | -17.84 | -20.43 to -7.24 | 2/18/0 | 0.0017 | -11.49 | -18.85 to -8.48 | 3/22/0 | 0.0014 |
| INJ030 | -20.82 | -26.99 to -17.84 | 1/19/0 | 0.0006 | -20.30 | -25.70 to -15.56 | 2/23/0 | 0.0002 |
| INJ010 | -38.51 | -43.56 to -27.13 | 1/19/0 | 0.0006 | -32.60 | -41.16 to -24.53 | 1/24/0 | <0.0001 |

Note. Difference = FAT share minus D_GE4 share, each expressed as a percentage of the reported total (TOTAL), which includes OTH and UNK in the denominator. 2024 n = 20 paired country-years; 2014 n = 25. CI = bootstrap 95% percentile interval (2,000 replicates, seed 20261225). BH q values are computed within the 12-type family from the two-sided Wilcoxon p values. Source: results_v02_addendum.json (paired_total_denominator).

### Table 4. Within-country paired change in injury type shares, 2014 to 2024 (percentage points)

Panel A. D_GE4 (n = 27 countries in the main sample in both years)

| Injury type | n | Median change (pp) | Q1–Q3 | Up/Down/Unchanged | Bootstrap 95% CI | Wilcoxon p | Permutation p (median) | Sign test p | BH q |
|---|---|---|---|---|---|---|---|---|---|
| INJ010 | 27 | +2.06 | -1.58 to +4.29 | 17/10/0 | -1.03 to +3.41 | 0.1184 | 0.1136 | 0.2478 | 0.2950 |
| INJ120 | 27 | +0.22 | -0.14 to +0.47 | 16/8/3 | 0.00 to +0.42 | 0.1229 | 0.1150 | 0.1516 | 0.2950 |
| INJ020 | 27 | +0.01 | -2.50 to +1.04 | 14/13/0 | -1.57 to +0.78 | 0.5011 | 1.0000 | 1.0000 | 0.6013 |
| INJ080 | 27 | 0.00 | -0.02 to 0.00 | 10/11/6 | -0.01 to 0.00 | 0.3392 | 1.0000 | 1.0000 | 0.5649 |
| INJ090 | 27 | 0.00 | -0.05 to +0.01 | 9/12/6 | -0.04 to +0.01 | 0.4140 | 1.0000 | 0.6636 | 0.5649 |
| INJ110 | 27 | 0.00 | -0.12 to +0.18 | 13/13/1 | -0.07 to +0.15 | 0.4091 | 1.0000 | 1.0000 | 0.5649 |
| INJ100 | 27 | 0.00 | -0.03 to +0.01 | 10/14/3 | -0.02 to 0.00 | 0.4237 | 0.2864 | 0.5413 | 0.5649 |
| INJ070 | 27 | -0.02 | -0.07 to +0.08 | 12/15/0 | -0.05 to +0.03 | 0.6309 | 0.4046 | 0.7011 | 0.6883 |
| INJ040 | 27 | -0.11 | -0.55 to +0.02 | 10/17/0 | -0.41 to +0.01 | 0.0225 | 0.0130 | 0.2478 | 0.1350 |
| INJ060 | 27 | -0.20 | -0.60 to -0.03 | 5/21/1 | -0.44 to -0.04 | 0.0068 | 0.0302 | 0.0025 | 0.0816 |
| INJ030 | 27 | -0.60 | -2.90 to +2.77 | 13/14/0 | -1.85 to +2.68 | 0.7186 | 0.8463 | 1.0000 | 0.7186 |
| INJ050 | 27 | -0.66 | -1.60 to +0.21 | 8/19/0 | -1.07 to -0.02 | 0.1075 | 0.0662 | 0.0522 | 0.2950 |

Panel B. FAT (n = 19 countries in the main sample in both years)

| Injury type | n | Median change (pp) | Q1–Q3 | Up/Down/Unchanged | Bootstrap 95% CI | Wilcoxon p | Permutation p (median) | Sign test p | BH q |
|---|---|---|---|---|---|---|---|---|---|
| INJ120 | 19 | +5.97 | 0.00 to +15.12 | 12/4/3 | 0.00 to +15.12 | 0.0340 | 0.0398 | 0.0768 | 0.2040 |
| INJ010 | 19 | +1.17 | 0.00 to +3.10 | 14/3/2 | +0.03 to +3.10 | 0.0552 | 0.0904 | 0.0127 | 0.2208 |
| INJ020 | 19 | 0.00 | -3.33 to +0.96 | 7/9/3 | -2.87 to +0.96 | 0.6791 | 1.0000 | 0.8036 | 0.7408 |
| INJ030 | 19 | 0.00 | 0.00 to 0.00 | 4/2/13 | 0.00 to 0.00 | 0.6002 | 1.0000 | 0.6875 | 0.7202 |
| INJ040 | 19 | 0.00 | -0.85 to 0.00 | 2/8/9 | -0.32 to 0.00 | 0.1141 | 1.0000 | 0.1094 | 0.3423 |
| INJ070 | 19 | 0.00 | 0.00 to 0.00 | 4/3/12 | 0.00 to 0.00 | 0.2041 | 1.0000 | 1.0000 | 0.4898 |
| INJ090 | 19 | 0.00 | 0.00 to 0.00 | 2/1/16 | 0.00 to 0.00 | 0.5930 | 1.0000 | 1.0000 | 0.7202 |
| INJ100 | 19 | 0.00 | 0.00 to 0.00 | 2/2/15 | 0.00 to 0.00 | 0.4652 | 1.0000 | 1.0000 | 0.6978 |
| INJ110 | 19 | 0.00 | -1.92 to +0.44 | 7/8/4 | -0.85 to +0.44 | 0.8647 | 1.0000 | 1.0000 | 0.8647 |
| INJ060 | 19 | -0.40 | -2.82 to 0.00 | 3/10/6 | -1.38 to 0.00 | 0.3107 | 0.0911 | 0.0923 | 0.5326 |
| INJ080 | 19 | -1.11 | -8.70 to 0.00 | 4/12/3 | -7.14 to 0.00 | 0.0200 | 0.0380 | 0.0768 | 0.2040 |
| INJ050 | 19 | -3.18 | -9.94 to +3.38 | 8/11/0 | -8.59 to +3.38 | 0.2684 | 0.4623 | 0.6476 | 0.5326 |

Note. Change = 2024 share minus 2014 share in percentage points, each share expressed as a percentage of the 12 classified injury types. S3 = pre-specified 2014 to 2024 paired change. p values are two-sided. Benjamini–Hochberg q values are computed within the 12-type family from the Wilcoxon p values.

### Table 4B. Within-country paired change from 2014 to 2024 in the primary trend sample excluding the 2014 break-in-series flagged countries (percentage points)

| Injury type | D_GE4 median change (pp) | D_GE4 95% CI | D_GE4 up/down/equal | D_GE4 BH q | FAT median change (pp) | FAT 95% CI | FAT up/down/equal | FAT BH q |
|---|---|---|---|---|---|---|---|---|
| INJ010 | +2.65 | 0.33 to 4.73 | 16/7/0 | 0.2064 | +1.17 | 0.03 to 3.10 | 13/2/2 | 0.1636 |
| INJ020 | +0.01 | -1.60 to 0.78 | 12/11/0 | 0.5721 | 0.00 | -3.33 to 0.96 | 6/8/3 | 0.6002 |
| INJ030 | -0.60 | -2.17 to 2.77 | 11/12/0 | 0.7518 | 0.00 | 0.00 to 0.00 | 4/1/12 | 0.6002 |
| INJ040 | -0.19 | -0.41 to 0.01 | 9/14/0 | 0.2064 | 0.00 | -0.85 to 0.00 | 2/8/7 | 0.3423 |
| INJ050 | -0.29 | -1.07 to -0.02 | 7/16/0 | 0.3210 | -3.35 | -9.94 to 3.88 | 7/10/0 | 0.4826 |
| INJ060 | -0.20 | -0.44 to -0.08 | 5/17/1 | 0.2064 | -0.40 | -1.38 to 0.00 | 2/9/6 | 0.5716 |
| INJ070 | -0.02 | -0.06 to 0.08 | 11/12/0 | 0.8329 | 0.00 | 0.00 to 0.00 | 3/3/11 | 0.6002 |
| INJ080 | 0.00 | -0.01 to 0.00 | 7/10/6 | 0.5355 | -1.11 | -7.14 to 0.00 | 4/11/2 | 0.1636 |
| INJ090 | 0.00 | -0.04 to 0.00 | 7/11/5 | 0.5355 | 0.00 | 0.00 to 0.00 | 2/1/14 | 0.6002 |
| INJ100 | 0.00 | -0.03 to 0.01 | 9/12/2 | 0.5355 | 0.00 | 0.00 to 0.00 | 2/2/13 | 0.6002 |
| INJ110 | -0.01 | -0.07 to 0.13 | 10/12/1 | 0.8329 | 0.00 | -0.43 to 0.59 | 7/6/4 | 0.6002 |
| INJ120 | +0.13 | -0.07 to 0.33 | 13/8/2 | 0.5355 | +6.48 | 0.00 to 21.37 | 11/4/2 | 0.1636 |

Note. Trend sample = countries whose 2014 record carried no break-in-series flag (BE, EL, FR, NL, NO excluded) and which were in the main sample in both years: D_GE4 n = 23, FAT n = 17. Change = 2024 share minus 2014 share, each share expressed as a percentage of the 12 classified injury types. CI = bootstrap 95% percentile interval (2,000 replicates, seed 20261225). BH q values are computed within the 12-type family from the two-sided Wilcoxon p values. Under the reported-total denominator the D_GE4 changes were +2.94 (INJ010), -0.20 (INJ050) and +0.13 (INJ120) points and the FAT changes +1.15, -2.70 and +5.16 points. Source: results_v02_addendum.json (trend_restricted_bflag).

### Table 5. 2024 sector-level D_GE4 injury type composition and leading types (21 NACE one-digit sections; median share %, row-level main filter)

Panel A. Median share of each injury type by section

| Sector | n | INJ010 | INJ020 | INJ030 | INJ040 | INJ050 | INJ060 | INJ070 | INJ080 | INJ090 | INJ100 | INJ110 | INJ120 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A | 28 | 35.76 | 23.58 | 21.61 | 1.09 | 3.10 | 1.02 | 0.13 | 0.00 | 0.00 | 0.00 | 0.05 | 1.78 |
| B | 27 | 37.50 | 22.48 | 25.00 | 0.42 | 1.11 | 0.87 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| C | 28 | 46.45 | 17.13 | 18.44 | 1.16 | 2.06 | 2.87 | 0.17 | 0.00 | 0.00 | 0.03 | 0.13 | 0.64 |
| D | 27 | 33.33 | 17.23 | 28.57 | 0.00 | 2.80 | 4.04 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| E | 28 | 38.41 | 17.03 | 29.62 | 0.42 | 2.67 | 1.07 | 0.16 | 0.00 | 0.00 | 0.00 | 0.00 | 1.14 |
| F | 28 | 38.06 | 23.33 | 22.96 | 0.99 | 3.34 | 1.68 | 0.09 | 0.00 | 0.02 | 0.00 | 0.19 | 1.09 |
| G | 28 | 45.62 | 15.82 | 25.76 | 0.40 | 2.64 | 1.36 | 0.09 | 0.00 | 0.01 | 0.00 | 0.26 | 0.89 |
| H | 28 | 32.79 | 17.75 | 30.12 | 0.28 | 3.62 | 0.67 | 0.15 | 0.00 | 0.03 | 0.00 | 0.57 | 2.06 |
| I | 28 | 43.84 | 12.59 | 18.92 | 0.27 | 2.28 | 10.99 | 0.03 | 0.00 | 0.00 | 0.00 | 0.12 | 0.56 |
| J | 28 | 30.77 | 22.32 | 28.52 | 0.00 | 2.46 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 1.45 |
| K | 27 | 32.60 | 23.82 | 28.30 | 0.00 | 2.98 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 1.94 |
| L | 26 | 36.31 | 20.11 | 26.16 | 0.00 | 2.70 | 0.62 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| M | 28 | 36.25 | 24.11 | 22.27 | 0.31 | 3.38 | 0.89 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 1.11 |
| N | 28 | 38.75 | 18.07 | 25.52 | 0.50 | 2.08 | 1.59 | 0.28 | 0.00 | 0.00 | 0.00 | 0.09 | 1.12 |
| O | 28 | 29.64 | 17.25 | 37.42 | 0.12 | 3.41 | 0.87 | 0.30 | 0.00 | 0.00 | 0.00 | 0.29 | 1.60 |
| P | 28 | 26.49 | 21.01 | 31.83 | 0.09 | 4.07 | 1.53 | 0.09 | 0.00 | 0.00 | 0.00 | 0.04 | 0.70 |
| Q | 27 | 29.72 | 15.16 | 34.03 | 0.05 | 3.85 | 2.27 | 0.25 | 0.00 | 0.00 | 0.00 | 0.57 | 0.94 |
| R | 28 | 26.14 | 21.11 | 39.52 | 0.03 | 2.90 | 0.69 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.77 |
| S | 28 | 29.84 | 19.71 | 29.39 | 0.00 | 3.74 | 1.78 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.12 |
| T | 13 | 14.29 | 21.28 | 36.63 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| U | 14 | 42.39 | 0.00 | 30.95 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Panel B. Leading and second-leading injury types

| Sector | n | Leading type | Leading median % | Second type | Second median % | Gap (pp) | Top-two tie (<5 pp) |
|---|---|---|---|---|---|---|---|
| A | 28 | INJ010 | 35.76 | INJ020 | 23.58 | 12.17 | No |
| B | 27 | INJ010 | 37.50 | INJ030 | 25.00 | 12.50 | No |
| C | 28 | INJ010 | 46.45 | INJ030 | 18.44 | 28.01 | No |
| D | 27 | INJ010 | 33.33 | INJ030 | 28.57 | 4.76 | Yes |
| E | 28 | INJ010 | 38.41 | INJ030 | 29.62 | 8.79 | No |
| F | 28 | INJ010 | 38.06 | INJ020 | 23.33 | 14.72 | No |
| G | 28 | INJ010 | 45.62 | INJ030 | 25.76 | 19.86 | No |
| H | 28 | INJ010 | 32.79 | INJ030 | 30.12 | 2.67 | Yes |
| I | 28 | INJ010 | 43.84 | INJ030 | 18.92 | 24.92 | No |
| J | 28 | INJ010 | 30.77 | INJ030 | 28.52 | 2.25 | Yes |
| K | 27 | INJ010 | 32.60 | INJ030 | 28.30 | 4.30 | Yes |
| L | 26 | INJ010 | 36.31 | INJ030 | 26.16 | 10.15 | No |
| M | 28 | INJ010 | 36.25 | INJ020 | 24.11 | 12.14 | No |
| N | 28 | INJ010 | 38.75 | INJ030 | 25.52 | 13.23 | No |
| O | 28 | INJ030 | 37.42 | INJ010 | 29.64 | 7.77 | No |
| P | 28 | INJ030 | 31.83 | INJ010 | 26.49 | 5.34 | No |
| Q | 27 | INJ030 | 34.03 | INJ010 | 29.72 | 4.32 | Yes |
| R | 28 | INJ030 | 39.52 | INJ010 | 26.14 | 13.38 | No |
| S | 28 | INJ010 | 29.84 | INJ030 | 29.39 | 0.44 | Yes |
| T | 13 | INJ030 | 36.63 | INJ020 | 21.28 | 15.35 | No |
| U | 14 | INJ010 | 42.39 | INJ030 | 30.95 | 11.44 | No |

Note. n = number of countries with a valid sector row in the main sample (row-level UNK ≤20%). Leading type is the type with the largest country median. Sections with a top-two gap below 5 percentage points are treated as tied and are not assigned a single leading type. Sector codes: A agriculture, forestry and fishing; B mining and quarrying; C manufacturing; D electricity, gas, steam and air conditioning supply; E water supply, sewerage, waste management and remediation; F construction; G wholesale and retail trade, repair of motor vehicles; H transportation and storage; I accommodation and food service; J information and communication; K financial and insurance; L real estate; M professional, scientific and technical; N administrative and support service; O public administration and defence; P education; Q human health and social work; R arts, entertainment and recreation; S other service; T activities of households as employers; U activities of extraterritorial organisations and bodies.

### Table 6. 2024 sector-level FAT composition and sector within-country-year FAT minus D_GE4 paired differences (11 sections with ≥10 main-sample countries)

Panel A. Median FAT share of each injury type and fatal count characteristics

| Sector | n | Median fatal count | <10 fatal n | <20 fatal n | INJ010 | INJ020 | INJ030 | INJ040 | INJ050 | INJ060 | INJ070 | INJ080 | INJ090 | INJ100 | INJ110 | INJ120 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A | 17 | 4.0 | 10 | 11 | 0.00 | 0.00 | 0.00 | 0.00 | 30.00 | 0.00 | 0.00 | 6.52 | 0.00 | 0.00 | 0.00 | 22.22 |
| B | 10 | 1.0 | 9 | 10 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 16.67 |
| C | 20 | 7.0 | 13 | 16 | 0.00 | 3.37 | 0.00 | 0.00 | 27.78 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 33.33 |
| E | 12 | 4.0 | 11 | 12 | 0.00 | 0.00 | 0.00 | 0.00 | 25.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 35.42 |
| F | 18 | 13.5 | 8 | 11 | 0.00 | 1.69 | 0.00 | 0.00 | 19.68 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 46.43 |
| G | 13 | 4.0 | 7 | 11 | 0.00 | 0.00 | 0.00 | 0.00 | 15.38 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 42.86 |
| H | 19 | 9.0 | 10 | 15 | 0.00 | 0.00 | 0.00 | 0.00 | 22.22 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 58.33 |
| I | 13 | 1.0 | 13 | 13 | 0.00 | 0.00 | 0.00 | 0.00 | 50.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| M | 11 | 1.0 | 10 | 11 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| N | 16 | 3.5 | 13 | 14 | 0.00 | 0.00 | 0.00 | 0.00 | 15.48 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 25.00 |
| O | 15 | 2.0 | 14 | 15 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Panel B. Sector-level within-country-year FAT minus D_GE4 paired differences for INJ010 (P4) and INJ120 (P5)

| Sector | n pairs | INJ010 median (pp) | INJ010 95% CI | INJ010 pos/neg | INJ010 Wilcoxon p | INJ010 BH q | INJ120 median (pp) | INJ120 95% CI | INJ120 pos/neg | INJ120 Wilcoxon p | INJ120 BH q |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A | 17 | -33.57 | -41.75 to -19.30 | 2/15 | 0.0191 | 0.0210 | +18.71 | 0.00 to +43.43 | 10/4 | 0.0076 | 0.0167 |
| B | 10 | -30.98 | -42.86 to -17.61 | 1/9 | 0.0745 | 0.0745 | +16.05 | -0.35 to +94.74 | 5/2 | 0.0630 | 0.0770 |
| C | 19 | -41.29 | -52.94 to -33.08 | 0/19 | 0.0001 | 0.0006 | +33.17 | +10.56 to +54.55 | 14/2 | 0.0008 | 0.0037 |
| E | 12 | -31.31 | -45.92 to -24.20 | 1/11 | 0.0047 | 0.0065 | +34.14 | 0.00 to +70.58 | 8/2 | 0.0125 | 0.0206 |
| F | 18 | -36.42 | -43.72 to -27.61 | 1/17 | 0.0002 | 0.0007 | +45.64 | +22.58 to +67.16 | 14/0 | 0.0010 | 0.0037 |
| G | 13 | -34.84 | -45.94 to -21.52 | 1/12 | 0.0024 | 0.0044 | +42.59 | +19.45 to +84.00 | 10/1 | 0.0044 | 0.0121 |
| H | 19 | -30.49 | -35.43 to -23.72 | 0/19 | 0.0001 | 0.0006 | +57.45 | +47.64 to +81.93 | 16/1 | 0.0004 | 0.0037 |
| I | 12 | -43.00 | -46.89 to -26.73 | 1/11 | 0.0150 | 0.0183 | 0.00 | -1.02 to +59.24 | 4/5 | 0.3743 | 0.4117 |
| M | 11 | -38.05 | -43.63 to -27.44 | 0/11 | 0.0033 | 0.0052 | -0.34 | -1.87 to +73.19 | 3/6 | 0.8590 | 0.8590 |
| N | 16 | -31.73 | -44.94 to -18.27 | 1/15 | 0.0013 | 0.0029 | +22.19 | 0.00 to +42.47 | 9/4 | 0.0131 | 0.0206 |
| O | 15 | -23.21 | -43.75 to -18.56 | 1/13 | 0.0012 | 0.0029 | 0.00 | -0.50 to +65.70 | 7/5 | 0.0597 | 0.0770 |

Note. n = number of countries in the sector main sample (row-level UNK ≤20%). Median fatal count = median of the number of reported fatal accidents in the sector among contributing countries; <10 and <20 = number of countries with fewer than 10 and fewer than 20 fatal accidents in the sector. Sector paired differences use the 12 classified injury types as denominator. BH q values are computed within the 11-sector family for each injury type.

### Table 7. Between-country dispersion and fatal-count uncertainty in the national main samples, 2024

Panel A. 2024 D_GE4

| Injury type | n | Median | Q1–Q3 | IQR (pp) | Lowest (country) | Highest (country) | Range (pp) |
|---|---|---|---|---|---|---|---|
| INJ010 | 28 | 41.81 | 31.20–46.73 | 15.53 | 11.23 (NL) | 62.68 (MT) | 51.46 |
| INJ030 | 28 | 25.40 | 19.91–35.00 | 15.09 | 11.10 (RO) | 47.73 (IE) | 36.64 |
| INJ020 | 28 | 18.16 | 12.70–24.08 | 11.38 | 3.15 (MT) | 40.57 (BG) | 37.41 |
| INJ050 | 28 | 2.87 | 1.40–6.37 | 4.98 | 0.13 (MT) | 38.42 (DE) | 38.29 |
| INJ060 | 28 | 2.13 | 1.72–2.59 | 0.87 | 0.00 (IT) | 4.06 (RO) | 4.06 |
| INJ120 | 28 | 1.49 | 0.45–1.85 | 1.41 | 0.00 (DE) | 4.46 (IS) | 4.46 |
| INJ040 | 28 | 0.69 | 0.41–1.06 | 0.65 | 0.13 (MT) | 3.49 (RO) | 3.35 |
| INJ110 | 28 | 0.31 | 0.10–1.17 | 1.07 | 0.00 (CY) | 34.38 (NL) | 34.38 |
| INJ070 | 28 | 0.25 | 0.14–0.40 | 0.26 | 0.06 (LT) | 1.96 (IT) | 1.90 |
| INJ090 | 28 | 0.06 | 0.00–0.09 | 0.09 | 0.00 (BG) | 0.81 (DK) | 0.81 |
| INJ100 | 28 | 0.03 | 0.00–0.05 | 0.05 | 0.00 (CY) | 2.49 (IT) | 2.49 |
| INJ080 | 28 | 0.01 | 0.00–0.03 | 0.03 | 0.00 (AT) | 0.18 (BG) | 0.18 |

Panel B. 2024 FAT

| Injury type | n | Median | Q1–Q3 | IQR (pp) | Lowest (country) | Highest (country) | Range (pp) |
|---|---|---|---|---|---|---|---|
| INJ120 | 20 | 45.13 | 19.12–57.14 | 38.03 | 0.00 (DE) | 100.00 (CY) | 100.00 |
| INJ050 | 20 | 24.68 | 20.00–29.68 | 9.68 | 0.00 (CY) | 75.00 (MT) | 75.00 |
| INJ020 | 20 | 6.45 | 0.00–14.71 | 14.71 | 0.00 (CY) | 27.27 (NL) | 27.27 |
| INJ080 | 20 | 4.90 | 0.00–6.41 | 6.41 | 0.00 (CY) | 16.13 (RO) | 16.13 |
| INJ010 | 20 | 3.34 | 0.75–8.33 | 7.59 | 0.00 (CY) | 40.00 (IS) | 40.00 |
| INJ110 | 20 | 2.24 | 0.00–4.31 | 4.31 | 0.00 (CY) | 25.00 (MT) | 25.00 |
| INJ060 | 20 | 0.73 | 0.00–3.45 | 3.45 | 0.00 (AT) | 13.24 (HU) | 13.24 |
| INJ030 | 20 | 0.00 | 0.00–0.00 | 0.00 | 0.00 (AT) | 45.45 (NL) | 45.45 |
| INJ040 | 20 | 0.00 | 0.00–0.75 | 0.75 | 0.00 (AT) | 3.45 (PT) | 3.45 |
| INJ070 | 20 | 0.00 | 0.00–0.25 | 0.25 | 0.00 (AT) | 4.55 (NL) | 4.55 |
| INJ090 | 20 | 0.00 | 0.00–0.00 | 0.00 | 0.00 (AT) | 6.25 (FI) | 6.25 |
| INJ100 | 20 | 0.00 | 0.00–0.00 | 0.00 | 0.00 (AT) | 2.94 (HU) | 2.94 |

Panel C. Median country-level Wilson 95% interval in the 2024 FAT main sample

| Injury type | Median lower bound | Median upper bound | n countries |
|---|---|---|---|
| INJ120 | 28.10% | 64.23% | 20 |
| INJ050 | 14.08% | 44.10% | 20 |
| INJ020 | 2.65% | 24.62% | 20 |
| INJ080 | 1.68% | 16.89% | 20 |
| INJ010 | 1.02% | 21.21% | 20 |
| INJ110 | 0.63% | 13.52% | 20 |
| INJ060 | 0.31% | 15.16% | 20 |
| INJ030 | 0.00% | 10.55% | 20 |
| INJ040 | 0.00% | 10.55% | 20 |
| INJ070 | 0.00% | 11.94% | 20 |
| INJ090 | 0.00% | 10.55% | 20 |
| INJ100 | 0.00% | 10.90% | 20 |

Note. Dispersion statistics are country-level medians and quartiles across the national main sample (12-type denominator; UNK ≤20%). IQR and range in percentage points (pp). Wilson intervals are exact 95% binomial intervals computed for each country and summarised by the median of the lower and upper bounds across countries.

### Table 8. Summary of sensitivity analyses

| Analysis | Main analysis | Sensitivity result | Direction |
|---|---|---|---|
| S1 Denominator s13 (12 types + OTH) | 2024 paired difference INJ120 +44.75, INJ050 +19.96, INJ010 -38.73 pp (n = 20) | +39.15, +19.04, -38.32 pp; 2014 +29.30, +22.90, -32.99 pp | Same direction, smaller |
| S1 Denominator TOTAL | As above | 2024 +38.76, +18.36, -38.51 pp; 2014 +24.27, +21.39, -32.60 pp | Same direction |
| S2 UNK threshold 10% | 2024 D_GE4/FAT n = 28/20 | n = 26/19; INJ010 median 41.88%, FAT INJ120 43.59%; paired +43.06, +20.72, -38.12 pp | Similar |
| S2 UNK threshold 5% | As above | n = 25/14; INJ010 41.86%, FAT INJ120 48.19%; paired +46.65, +18.96, -32.92 pp | Same direction, wider CI |
| S3 FAT count ≥20 (national) | 2024 paired n = 20, P1 +44.75 pp | n = 15; +46.44, +19.19, -33.28 pp; 2014 n = 21; +38.34, +28.28, -34.86 pp | Same direction |
| S3 FAT count ≥10 (national) | As above | 2024 n = 17; +46.44, +20.72, -38.12 pp; 2014 n = 22; +39.74, +26.49, -36.45 pp | Same direction |
| S5 Excluding 2014 break-flagged countries (BE, EL, FR, NL, NO) | 2014 paired n = 25, +38.34/+24.70/-38.05 pp | 2014 n = 22; +39.76, +24.61, -39.76 pp; D_GE4 change +2.65/+0.13 pp (INJ010/INJ120); FAT change +1.17/-3.35/+6.48 pp | Same direction |
| S6 Fixed common panel | 2024 D_GE4 n = 28, INJ010 41.81% | D_GE4 n = 27, median 41.86%; FAT n = 19, medians 3.45% (INJ010), 25.00% (INJ050), 43.59% (INJ120) | Small change |
| S7 Leave-one-country-out | 2024 P1/P2/P3 +44.75, +19.96, -38.73 pp | Ranges +43.06 to +46.44; +19.19 to +20.72; -39.35 to -38.12 pp | Stable |
| S8 Sector filter comparison | Sector-row main filter | D_GE4 max absolute difference 2.86 pp (INJ010), 0.06 pp (INJ120), no leading change; FAT 0.00 pp, 16.67 pp (leading change B, N, O) | D_GE4 stable; FAT sensitive |
| S9 Pooled 2014 + 2024 sector FAT profile | 2024 sector FAT: INJ120 leading in 7/11 sections | Pooled counts: INJ120 leading in 3/11, INJ050 in 8/11; INJ120 range 14.44%–44.23% | Shifts to INJ050 |
| S10 Count-weighted paired means | 2024 equal-weight median +44.75 pp (INJ120) | 2024 weighted +37.68 (CI 18.69–54.39), +20.36 (15.42–24.78), -33.12 (-39.89 to -27.20) pp; 2014 +30.00, +20.51, -31.68 pp | Same direction, smaller |
| S11 EU27_2020 benchmark | 2024 country median INJ010 41.81% (D_GE4), INJ120 45.13% (FAT) | EU27 same-denominator: D_GE4 INJ010 30.71%, INJ030 27.61%, INJ050 21.31%, INJ120 1.01%; FAT INJ010 8.35%, INJ050 28.65%, INJ120 32.83% | Aggregate differs from country medians |
| S12 Leading type in valid sample (no UNK threshold) | 2024 D_GE4 leading INJ010 in 16/21, ties D, H, J, K, Q, S | Leading changed in H, J, S; ties D, H, J, K, P, S; FAT leading changed in B, N; ties A, B, M, O | Threshold-sensitive in 3 sections |
| S13 Excluding DE, IS, IT | 2024 D_GE4 n = 28; paired n = 20 | D_GE4 n = 25 (INJ010 41.86%), FAT n = 18 (INJ120 47.47%); paired n = 18; +46.61, +19.96, -39.46 pp | Small change |

Note. pp = percentage points. Main analysis uses the 12 classified injury types as denominator and UNK ≤20% main sample. Paired differences are median FAT minus D_GE4 (or 2024 minus 2014 for changes). CI = bootstrap 95% percentile interval (2,000 replicates, seed 20261225). Co-primary reported-total denominator series are given in Tables 2B and 3B, and the restricted trend sample in Table 4B. The S11 row order for FAT is INJ010, INJ050 and INJ120; 2024 FAT EU27 INJ050 is 28.65% and INJ120 is 32.83%. The EU27_2020 row is an external population-weighted benchmark on the same 12-type denominator and is not an analysis unit of the country-level paired design.

---

## Figure legends

**Figure 1.** Sample flow and reporting completeness, 2014 and 2024. Panel A: number of valid and main-sample countries by year and severity for non-fatal accidents with more than three days of absence (D_GE4) and fatal accidents (FAT). Panel B: median and maximum unspecified (UNK) injury type share of the reported total among valid country-years by year and severity; the horizontal line marks the 20% main-sample threshold. Source data: Figure1_source.csv.

**Figure 2.** National injury type composition in the 2024 and 2014 main samples. Median and interquartile range of the shares of the 12 classified injury types for D_GE4 and FAT, with the 12-type sum as denominator (reported-total denominator results in Table 2B). Source data: Figure2_source.csv.

**Figure 3.** Within-country-year FAT minus D_GE4 differences in injury type shares, 2024 and 2014. Median difference with bootstrap 95% confidence interval for each injury type, with the 12-type sum as denominator (reported-total denominator results in Table 3B); positive values indicate a higher share among fatal than non-fatal accidents. Source data: Figure3_source.csv.

**Figure 4.** Sector-level D_GE4 injury type composition in 2024. Panel A: median share of each of the 12 classified injury types for the 21 NACE one-digit sections (row-level main filter). Panel B: leading and second-leading injury type by section with the top-two gap; sections with a gap below 5 percentage points are marked as tied. Source data: Figure4_source.csv.

**Figure 5.** Sector-level FAT composition and sector paired differences in 2024. Panel A: median FAT share of each injury type for the 11 sections with at least 10 main-sample countries, with median fatal counts. Panel B: within-country-year FAT minus D_GE4 paired differences for INJ010 (P4) and INJ120 (P5) with bootstrap 95% confidence intervals. Source data: Figure5_source.csv.

---

*Internal working draft v0.3. Numbers traceable to `阶段2-Eurostat伤害类型行业/results_stage2.json`, `injury_industry_panel.csv` and `results_v02_addendum.json`; see Numbers_traceability.md, check_numbers_v03.py and 门禁核验_v0.3.md.*
