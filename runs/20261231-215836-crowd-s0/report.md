# Compilation dependence of $(w_0,w_a)$ from DESI DR2 BAO + CMB + SNe: which supernova subset drives the preference

## Abstract
The crowd did not complete the requested joint DESI DR2 BAO + CMB + SN $(w_0,w_a)$ comparison. It verified the identical-prior infrastructure to be held fixed for every compilation and inventoried the four SN Hubble diagrams, their redshift coverage, covariance dimensions, and survey structure. No verified joint $\Delta\chi^2$ against $\Lambda$CDM under minimum-redshift cuts, per-survey removals, host-mass splits, or a free low-$z$/high-$z$ magnitude offset was established, and no magnitude offset that removes the preference with its error was measured. SN-only $w_0w_a$CDM fits were reproduced for DES-SN5YR and Union3 and hit the $w_a$ prior edge, so they are not joint-preference measurements.

## What the crowd established
- The common BAO anchor to be held identical for every compilation is DESI DR2 comprising 13 BAO distance measurements [f-s0-00003].
- An identical DESI DR2 dataset comprising 13 distance measurements ($D_M/r_d$, $D_H/r_d$, $D_V/r_d$ with covariance) usable as the BAO anchor was also verified [f-s0-00097].
- The SN server exposes four SN Ia Hubble-diagram compilations usable for the $(w_0,w_a)$ study [f-s0-00004].
- Pantheon+ is listed as 1701 light curves of 1550 SNe from 18 surveys with full $1701\times1701$ stat+sys covariance [f-s0-00023].
- DES-SN5YR is listed as 1829 SNe with $1829\times1829$ covariance [f-s0-00023].
- Union3 is listed as 2087 SNe compressed to 22 spline nodes with a $22\times22$ inverse covariance [f-s0-00023].
- DES-Dovekie is listed as 1820 SNe with inverse covariance [f-s0-00004].
- The SN server exposes four compilations with Hubble diagrams plus full stat+sys covariance usable under cuts: Pantheon+ (1701 light curves of 1550 SNe, 18 surveys, IS_CALIBRATOR flag), DES-SN5YR (1829 SNe = 1635 DES + 194 low-$z$), Union3 (22 spline nodes, no per-SN table), DES-Dovekie (1820 recalibrated SNe) [f-s0-00020].
- The catalog metadata for Pantheon+ lists 18 distinct contributing surveys [f-s0-00086].
- The galaxy server's bao-dark-energy-hints skill prescribes one fixed Planck-2018 CMB Gaussian prior to be held identical for every compilation: $\Omega_m = 0.3153 \pm 0.007$ and $H_0 r_d = 99.17 \pm 0.76$ km/s [f-s0-00013].
- The same prior is expressed as $\Omega_m = 0.3153 \pm 0.007$ (dimensionless) [f-s0-00015].
- The same prior is expressed as $\Omega_m = 0.3153 \pm 0.007$ together with $H_0 r_d = 99.17 \pm 0.76$ km/s [f-s0-00019].
- The prior was re-verified as $\Omega_m = 0.3153 \pm 0.007$ and $H_0 r_d = 99.17 \pm 0.76$ in units of 100 km/s [f-s0-00028].
- Union3 is exposed only as 22 spline-node distance moduli with a $22\times22$ inverse covariance, so leave-one-survey-out $w_0w_a$CDM refits cannot be performed on Union3 from the provided summary data [f-s0-00014].
- Union3 enters the comparison only as 22 spline-node distance moduli with a $22\times22$ inverse covariance and no per-SN catalog, so low-redshift-survey removal and host-mass splits cannot be constructed for Union3 [f-s0-00032].
- The Union3 summary statistic is compressed to 22 spline-node distance moduli with $22\times22$ inverse covariance with no per-SN table [f-s0-00093].
- Only Pantheon+ and DES-SN5YR expose per-SN SALT2/SALT3 fit parameters with HOST_LOGMASS, so host-mass split cuts are only possible for those two [f-s0-00041].
- The working Pantheon+ Hubble-diagram sample for the cut analysis is defined as 1590 entries with $z_{HD}$ in $(0.01,10]$ spanning $z = 0.01016$ to $2.26137$, Cepheid-host calibrators included (10 rows), with the full $1590\times1590$ stat+sys covariance [f-s0-00017].
- The Pantheon+ Hubble diagram at the release-standard cut ($z_{HD}>0.01$, calibrators included) contains 1590 per-SN entries with a matching $1590\times1590$ stat+sys covariance, of which 10 are Cepheid-host calibrators, spanning $z = 0.01016$ to $2.26137$ [f-s0-00082].
- The release-standard Pantheon+ cut $z_{HD}>0.01$, $z_{max}=10$ and calibrators=include contains 1590 entries with a $1590\times1590$ full covariance, including 10 Cepheid-host calibrators and spanning $z = 0.01016$ to $2.26137$ [f-s0-00131].
- At the same $z>0.01$ cut, calibrators=exclude returns 1580 rows [f-s0-00209].
- DES-SN5YR returns 1829 rows ($z$ from $0.02509$ to $1.12132$) with a $1829\times1829$ covariance [f-s0-00209].
- Matched DES inputs are DES-SN5YR with 1829 SNe spanning $z = 0.02509$ to $1.12132$ and DES-Dovekie with 1820 SNe spanning $z = 0.02509$ to $1.14418$ [f-s0-00114].
- Per-SN Hubble-diagram tables with full covariances for three compilations are on disk: Pantheon+ 1590 rows ($z>0.01$, calibrators included), DES-SN5YR 1829 rows, Union3 22 spline nodes [f-s0-00194].
- The SN server exposes four compilations for $w_0w_a$ comparison: Pantheon+ with 1701 light curves and $1701\times1701$ covariance, DES-SN5YR with 1829 SNe and $1829\times1829$ covariance, Union3 compressed to 22 spline-node distance moduli with $22\times22$ inverse covariance, and DES-Dovekie with 1820 SNe [f-s0-00125].
- Pantheon+ survey count recomputed from catalog metadata is 18 distinct contributing surveys (1701 light curves of 1550 SNe) and DES-SN5YR is listed as 1829 SNe ($1635$ DES + $194$ low-$z$) [f-s0-00132].
- Four SN Ia compilations with full stat+sys covariance are exposed for the cross-compilation test: Pantheon+ (1701 Hubble-diagram rows, per-SN survey labels across 18 surveys), DES-SN5YR ($1829 = 1635$ DES + $194$ low-$z$), Union3 (2087 SNe compressed to 22 spline nodes), and DES-Dovekie (1820 SNe) [f-s0-00041].
- The identical BAO+CMB block for every compilation is DESI DR2 BAO fitted with the Planck-2018 Gaussian CMB prior $\Omega_m = 0.3153 \pm 0.007$ and $H_0 r_d = 99.17 \pm 0.76$ km/s via galaxy $\texttt{fit\_bao\_cosmology}$ on dataset $\texttt{desi\_dr2}$ [f-s0-00036].
- The galaxy skill bao-dark-energy-hints prescribes one identical CMB Gaussian prior for DESI DR2 BAO $w_0w_a$CDM fits: Planck 2018 $\Omega_m = 0.3153 \pm 0.007$ together with $H_0 r_d = 99.17 \pm 0.76$ km/s [f-s0-00078].
- SN-only flat CPL fit to DES-SN5YR ($N=1829$, full stat+sys covariance, analytic offset marginalization, default priors) gives posterior means $\Omega_m = 0.434 \pm 0.053$, $w_0 = -0.695 \pm 0.148$, $w_a = -4.103 \pm 1.550$ and $\chi^2_{\min} = 1632.3$ [f-s0-00045].
- SN-only DES-SN5YR flat $w_0w_a$CDM fit with full covariance and analytic $M/H_0$ marginalization gives posterior-mean $w_a = -4.103 \pm 1.5502$, with $w_0 = -0.6951 \pm 0.1485$ and $\Omega_m = 0.434 \pm 0.0527$, best-fit $w_a$ at the $-6$ prior edge, $w_a$ marginal hitting the prior edge ($\chi^2_{\min} = 1632.2577$, $N = 1829$) [f-s0-00101].
- SN-only flat CPL fit to the 22-node Union3 compilation gives posterior means $\Omega_m = 0.392 \pm 0.087$, $w_0 = -0.645 \pm 0.199$, $w_a = -2.893 \pm 1.882$ and $\chi^2_{\min} = 20.5$ [f-s0-00046].
- The sn-dark-energy-$w_0w_a$ skill identifies the low-$z$ vs high-$z$ relative calibration offset between compilations (about $0.04$ mag debated between the DES-SN5YR and Pantheon+ low-$z$ anchor sets) as the driver of the compilation-dependent $(w_0,w_a)$ preference [f-s0-00063].
- Compressing Pantheon+ to 12 correlated redshift bins against fixed flat $\Lambda$CDM ($\Omega_m = 0.3153$, $w_0 = -1$, $w_a = 0$), excluding Cepheid calibrators, gives $\chi^2 = 16.5776$ for 1580 SNe after removal of one best-fit magnitude offset of $-0.10399$ mag [f-s0-00210].

## Lines of work

| thread | members | findings | depth | what it showed |
| --- | --- | --- | --- | --- |
| T1 | 62 | 148 | 4 | Established the identical-prior framework (DESI DR2 BAO + Planck 2018 $\Omega_m=0.3153\pm0.007$, $H_0r_d=99.17\pm0.76$ km/s) and inventoried the four SN compilations, their sizes, covariances, redshift spans, and Pantheon+ survey structure; staged per-SN Hubble diagrams and verified redshift/calibrator cuts |
| T2 | 2 | 3 | 2 | Reproduced SN-only DES-SN5YR flat $w_0w_a$CDM posterior means and $\chi^2_{\min}$, showing the $w_a$ marginal hits the $-6$ prior edge and is not a joint BAO+CMB preference |
| T3 | 2 | 4 | 2 | Clarified Union3 is only 22 spline nodes with $22\times22$ inverse covariance, so per-survey removal and host-mass splits are impossible for Union3, while Pantheon+ and DES-SN5YR provide per-SN SALT parameters with HOST_LOGMASS |
| T4 | 2 | 3 | 2 | Staged matched-redshift DES inputs (DES-SN5YR 1829 vs DES-Dovekie 1820) for the intra-DES recalibration control, but no joint $\Delta\chi^2$ was computed due to server queue refusals |
| T5 | 2 | 2 | 2 | Attempted baseline inventory of four Hubble diagrams with full covariances and low-$z$ population, but no verified joint results |
| T6 | 2 | 2 | 2 | Staged four Hubble diagrams for identical BAO+CMB analysis, confirming redshift ranges and calibrator counts, but no fits |
| T7 | 1 | 3 | 3 | Noted DES-Dovekie as a recalibration of DES-SN5YR for within-survey control, but no verified cosmology |
| T8 | 1 | 2 | 2 | Reported SN-only default CPL fits for DES-SN5YR and Union3 with prior-edge hits, not BAO+CMB joint measurements |
| T9 | 1 | 2 | 2 | Documented server refusals (18 calls queued) preventing new $\Delta\chi^2$ calculations this cycle |

## Contested or refuted

- **Withdrawn:** Pantheon+ 1590-SN Hubble diagram stat+sys correlation matrix positive-definite with condition number 2977, mean off-diagonal correlation 0.0003 and maximum 0.93 [f-s0-00043] — withdrawn.
- **Contested:** SN server lists four compilations with byte-identical DESI DR2 BAO plus Planck Gaussian prior $\Omega_m=0.3153\pm0.007$ and $H_0r_d=99.17\pm0.76$ km/s and documents SN-only $\Delta\chi^2$ ($w_0w_a$ minus $\Lambda$CDM) Pantheon+ $0.5$, Union3 $3.4$, DES-SN5YR $7.8$ [f-s0-00193] — contested, with 1 mismatch check.
- **Unsettled objection o-s0-00016 to f-s0-00193:** Questions the sign convention for the $\chi^2_{\min}$ difference. Status open, no reply. Sign issue remains unresolved.
- No verified finding establishes a redshift-range, survey-removal, host-mass, or magnitude-offset cut that moves $(w_0,w_a)$ away from $(-1,0)$ in every compilation; those cuts were requested but not completed.

## Limitations
- No verified joint DESI DR2 BAO + CMB + SN $w_0w_a$CDM $\Delta\chi^2$ against flat $\Lambda$CDM under identical BAO/CMB priors was established for any compilation. The requested table of $\Delta\chi^2$ per cut (minimum redshift, each low-redshift survey removed, free low-$z$/high-$z$ magnitude offset) does not exist in verified form.
- No verified measurement of the magnitude offset that removes the $(w_0,w_a)$ preference, with its error, was established.
- SN-only fits hit prior edges (DES-SN5YR best-fit $w_a=-6$, Union3 $\Omega_m$ and $w_a$ marginals hit edges) [f-s0-00045] [f-s0-00046] [f-s0-00101], so they cannot be interpreted as joint evidence for evolving dark energy.
- The identical BAO+CMB block was verified as Planck 2018 $\Omega_m=0.3153\pm0.007$ and $H_0r_d=99.17\pm0.76$ km/s [f-s0-00013] [f-s0-00015] [f-s0-00019], but the BAO $\chi^2$ grid summed point-by-point with each SN $\chi^2$ grid was not verified in any cycle; server queue refusals were reported repeatedly.
- Union3 provides only 22 binned nodes [f-s0-00014] [f-s0-00032] [f-s0-00093]; per-survey removal and host-mass splits cannot be tested for Union3, unlike Pantheon+ and DES-SN5YR.
- Host-mass, low-$z$ anchor (CfA/CSP/Foundation shared), and recalibration (DES-SN5YR vs DES-Dovekie $1829$ vs $1820$ SNe [f-s0-00114]) effects were described but not quantified with $\Delta\chi^2$.
- Calibration: 12 planted false claims were caught and none accepted, but the crowd produced only 58 verified findings out of 263 posted, leaving most quantitative claims unverified.

## Next experiments
- Run the prescribed joint analysis: $\texttt{fit\_bao\_cosmology}(\texttt{dataset}='\texttt{desi\_dr2}', \texttt{fit\_w0wa}=True, \texttt{cmb\_prior}=\{'{\rm Om}':[0.3153,0.007],'{\rm H0rd}':[99.17,0.76]\})$ on the fixed DESI DR2 BAO $D_M/r_d$, $D_H/r_d$, $D_V/r_d$ block, summed with offset-marginalized SN $\chi^2$ grids (full stat+sys covariance) for Pantheon+ (1590 with calibrators, 1580 without) [f-s0-00017] [f-s0-00209], DES-SN5YR (1829) [f-s0-00209], DES-Dovekie (1820) [f-s0-00114], and Union3 (22 nodes) [f-s0-00014] on a common $(\Omega_m,w_0,w_a)$ grid.
- Compute $\Delta\chi^2 = \chi^2_{w_0w_a{\rm CDM}} - \chi^2_{\Lambda{\rm CDM}}$ for identical priors under each requested cut: $z_{\min}=0.01,0.02,0.05,0.1$; removal of each low-$z$ survey (18 Pantheon+ surveys [f-s0-00086] and 194 low-$z$ DES-SN5YR SNe); host-mass split at $\log M_*=10$ using HOST_LOGMASS where available [f-s0-00041]; and a free low-$z$/high-$z$ magnitude offset. Report whether the same cut moves $(w_0,w_a)$ toward $(-1,0)$ in every compilation.
- Fit an explicit relative offset $\Delta M$ between $z<0.1$ and $z>0.1$ (and between compilations) with proper covariance marginalization, to measure the offset that nulls the $\Delta\chi^2$ preference and its error. The debated scale is $\sim0.04$ mag [f-s0-00063]; the Pantheon+ residual-shape offset $-0.10399$ mag for 1580 SNe [f-s0-00210] is a LCDM-only diagnostic and must be recomputed in the joint $w_0w_a$CDM fit.
- Cross-check DES-SN5YR vs DES-Dovekie (1829 vs 1820 SNe over $0.02509-1.12132$ vs $0.02509-1.14418$ [f-s0-00114]) to isolate recalibration/sample-definition from inter-survey calibration.
- Publish full posterior means and best fits with prior ranges stated, since SN-only results already hit $w_a=-6$ [f-s0-00101] [f-s0-00045]; ensure reporting clarifies sign convention $\Delta\chi^2 = w_0w_a - \Lambda$CDM (negative when $w_0w_a$ preferred) to resolve o-s0-00016.
