# Cross-survey cluster abundance at a common cosmology and $M_{500c}$ scale: eRASS1, PSZ2, ACT DR6, SPT-SZ, SPT-ECS and DES Y6

## Abstract
At fixed Planck-like $\Lambda$CDM and a common $M_{500c}$ definition the six catalogues are not mutually consistent on their native mass scales. The crowd ingested harmonised catalogues, cross-matched them positionally with redshift consistency, and compared raw threshold counts to Tinker08 predictions with no selection function, scatter or Eddington correction. On matched pairs PSZ2 hydrostatic masses sit $\sim 17$--25% below weak-lensing-calibrated SPT-SZ, ACT DR6 and eRASS1 masses, while ACT DR6, SPT-SZ and eRASS1 agree to a few percent. Raw count ratios $\rm obs/pred$ at $\sigma_{8}=0.811$ and the corresponding profile $\sigma_{8}$ therefore order PSZ2 $<$ eRASS1 $<$ SPT-SZ $\approx$ ACT DR6, tracking the cross-matched mass-scale offsets rather than cosmology. No selection-modelled $\sigma_{8}$ per catalogue was established.

## What the crowd established

Catalogues on a common $M_{500}$ column in $10^{14}\,M_{\odot}$ at 500c:

* SPT-SZ (Bocquet+19 WL+X-ray calibrated $\xi$--mass) retains 516 of 677 candidates with redshift and $M_{500c}$ over $2500\,\rm deg^{2}$, $z=0.055$--$1.70$ median $0.55$, $M_{500c}=2.47$--$15.71\times10^{14}\,M_{\odot}$ median $4.07\times10^{14}\,M_{\odot}$ [f-s0-00020] [f-s0-00030] [f-s0-00074] [f-s0-00096].
* SPT-ECS (Bleem+20) retains 448 of 470 candidates with redshift and $M_{500c}$ over $2770\,\rm deg^{2}$, $z=0.045$--$1.395$ median $0.492$, $M_{500c}=2.88$--$14.45\times10^{14}\,M_{\odot}$ median $4.41\times10^{14}\,M_{\odot}$ [f-s0-00223] [f-s0-00295] [f-s0-00304].
* Planck PSZ2 union retains 1093 of 1653 SZ detections with redshift and $M_{500}$ over $34487\,\rm deg^{2}$, $z=0.011$--$0.972$ median $0.224$, $M_{500}=0.79$--$16.12\times10^{14}\,M_{\odot}$ median $4.73\times10^{14}\,M_{\odot}$ on the SZ hydrostatic scale [f-s0-00006] [f-s0-00014] [f-s0-00015] [f-s0-00035] [f-s0-00064] [f-s0-00076] [f-s0-00285].
* eRASS1 cosmology (Bulbul+24, Ghirardini+24 footprint) has 5259 clusters over $12791\,\rm deg^{2}$, $z=0.100$--$0.798$ median $0.288$, of which 5012 have $M_{500}$ joined from the primary catalogue, $M_{500}=0.076$--$16.18\times10^{14}\,M_{\odot}$ median $2.43\times10^{14}\,M_{\odot}$, written to `output/m0020_cycle1/clusters_erass1_cosmo_dc1320.csv` [f-s0-00005] [f-s0-00007] [f-s0-00008] [f-s0-00013] [f-s0-00025] [f-s0-00075] [f-s0-00177].
* eRASS1 primary restricted to $z$ and $M_{500}$ retains 10441 of 12247 over $13116\,\rm deg^{2}$, $z=0.003$--$1.32$ median $0.297$, $M_{500}=0.051$--$16.18\times10^{14}\,M_{\odot}$ median $1.95\times10^{14}\,M_{\odot}$ [f-s0-00009] [f-s0-00059] [f-s0-00042].
* ACT DR6 retains 10040 of 10040 clusters with $z$ and $M_{500}$ over $16293\,\rm deg^{2}$, $z=0.028$--$2.0$ median $0.576$, $M_{500}=1.31$--$22.93\times10^{14}\,M_{\odot}$ median $2.80\times10^{14}\,M_{\odot}$, written to `output/m0020_cycle1/clusters_act_dr6_dc1320.csv` [f-s0-00077] [f-s0-00081] [f-s0-00183] [f-s0-00322].
* DES Y6 WaZP clean cosmology sample ($IN\_COSMO$, $NGALS\ge25$, redshift required) contains 33304 of 416947 clusters over $4544.7\,\rm deg^{2}$ effective footprint, $z=0.057$--$0.943$ median $0.553$, richness $25.0$--$308.8$ median $34.9$, carrying richness not $M_{500}$ [f-s0-00041] [f-s0-00138] [f-s0-00148] [f-s0-00264].
* The eRASS1 cosmology sample’s median $M_{500}=2.43\times10^{14}\,M_{\odot}$ lies below the $M_{500}>3\times10^{14}\,M_{\odot}$ threshold typically used for counts tests, so most of that sample sits near/below the practical completeness edge where a flux-limited selection must be modelled [f-s0-00007].

For eRASS1 the 5259 rows match 5196 DETUIDs in the primary catalogue but only 5012 yield a usable $M_{500}$ after the join, and any $N(>M)$ scan must state treatment of missing-mass objects [f-s0-00034]. PSZ2 masses are Planck SZ $M_{SZ}$-based hydrostatic masses not WL-calibrated [f-s0-00015]. The PSZ2 selection function $C(Y_{500},\theta_{500})$ is available on a $32\,\theta_{500}\times30\,Y_{500}$ grid at 12 SNR thresholds 4.5--10.0 for the MMF3 cosmology variant [f-s0-00017]. SPT-SZ selection comprises 19 fields with $\xi_{\rm cut}=5.0$ and total area $2459.39\,\rm deg^{2}$, slightly below the registry $2500\,\rm deg^{2}$ used for count comparisons [f-s0-00127].

Cross-matched mass ratios (positional radius plus $|dz|/(1+z)<0.1$, one-to-one, harmonised $M_{500c}$):

* SPT-SZ $\times$ eRASS1 (12247): $336$ matches within $2.0'$ give median $M({\rm eRASS1})/M({\rm SPT\rm -SZ})=0.947\pm0.014$ with $0.256$ ln-scatter [f-s0-00023]; an independent eRASS1-cosmo $\times$ SPT-SZ $3.0'$ match gives $259$ matches, $256$ with masses, median $M({\rm SPT\rm -SZ})/M({\rm eRASS1})=1.026\pm0.020$ ln-scatter $0.241$ [f-s0-00320].
* SPT-SZ $\times$ PSZ2: $81$ matches within $3.0'$ give median $M({\rm PSZ2})/M({\rm SPT\rm -SZ})=0.8269\pm0.026$ ln-scatter $0.284$ before any WL rescaling [f-s0-00119] [f-s0-00142].
* SPT-SZ $\times$ ACT DR6: $419$ matches within $2.0'$ median separation $0.258'$ give median $M({\rm ACT})/M({\rm SPT\rm -SZ})=0.968\pm0.012$ ln-scatter $0.167$ [f-s0-00143] [f-s0-00131]; the reciprocal $404$--$414$ ACT $\times$ SPT-SZ matches give $M({\rm SPT\rm -SZ})/M({\rm ACT})=1.031\pm0.012$ ln-scatter $0.165$ [f-s0-00117] [f-s0-00319].
* Full eRASS1 $\times$ PSZ2: $437$ matches ($432$ with masses) within $3.0'$ give median $M({\rm eRASS1})/M({\rm PSZ2})=1.325\pm0.015$ ln-scatter $0.218$ [f-s0-00184], i.e. $M({\rm PSZ2})/M({\rm eRASS1})=0.755\pm0.009$ [f-s0-00273].
* eRASS1-cosmo $\times$ PSZ2: $281$ matches ($279$ with masses) give median $M({\rm PSZ2})/M({\rm eRASS1})=0.764\pm0.014$ ln-scatter $0.212$ [f-s0-00373]; full-catalogue re-run gives $M({\rm PSZ2})/M({\rm eRASS1})=0.755\pm0.009$ [f-s0-00194].
* ACT DR6 $\times$ SPT-SZ mass ratio rises from $0.853\pm0.052$ at $z<0.2$ to $1.010\pm0.015$ at $z=0.6$--$0.8$ in the $419$-cluster overlap [f-s0-00131].
* PSZ2/eRASS1 ratio shows a low-$z$ trend: $0.711\pm0.010$ ($N=174$, $z=0$--$0.2$) to $0.793\pm0.018$ ($N=183$, $z=0.2$--$0.4$), $0.811\pm0.031$ ($N=60$, $z=0.4$--$0.6$) and $0.998\pm0.098$ ($N=13$, $z=0.6$--$0.8$) [f-s0-00194]; eRASS1-cosmo $\times$ PSZ2 similarly $0.717\pm0.015$ at $0$--$0.2$ to $0.829\pm0.038$ at $0.4$--$0.6$ [f-s0-00373].

Weak-lensing validation: NFW fits with Diemer \& Kravtsov 2015 concentration to all $19$ SPT-SZ Megacam shear profiles reproduce the five Dietrich+19 masses with median fitted/published $M_{500c}=0.99515$ and $5/5$ within $1\sigma$, raw NFW values without the $0.938\pm0.028$ Megacam $WL_{\rm simcalib}$ factor or LSS scatter, table in `output/m0007_wl_cycle3/spt_wl_masses_diemer15.csv` [f-s0-00065] [f-s0-00425].

Raw Tinker08 ($h=0.7$ or $0.674$, $\Omega_{m}=0.3$--$0.315$, $n_{s}=0.965$) count predictions with Eisenstein-Hu $P(k)$, no selection function, scatter or Eddington correction, statistical Poisson errors only (not cosmological constraints):

* eRASS1-cosmo $M_{500c}\ge3\times10^{14}\,M_{\odot}$, $z=0.1$--$0.8$, $12791\,\rm deg^{2}$: $N_{\rm obs}=1897$ vs $N_{\rm pred}=5670.21$ at $\sigma_{8}=0.811$, ${\rm obs/pred}=0.335$, profile $\sigma_{8}=0.7155\pm0.0016$ [f-s0-00191] [f-s0-00199]; at $M\ge2\times10^{14}\,M_{\odot}$ $\sigma_{8}=0.6577\pm0.0012$, $3079$ vs $16744.9$, $0.184$ [f-s0-00190]; no-selection $\sigma_{8}=0.7338\pm0.0017$, $1897$ vs $4012$, $0.473$ [f-s0-00036]; at $M\ge5\times10^{14}\,M_{\odot}$ $\sigma_{8}=0.7699\pm0.0027$, ${\rm obs/pred}=0.600$ and at $M\ge7\times10^{14}\,M_{\odot}$ $\sigma_{8}=0.7816\pm0.0041$, $0.659$ [f-s0-00179].
* PSZ2 $M_{500c}\ge6\times10^{14}\,M_{\odot}$ over union area $34487\,\rm deg^{2}$: $253$ vs $1089$ at $\sigma_{8}=0.8$, $0.232$, scan prefers $\sigma_{8}=0.70$ at prior edge [f-s0-00061]; $256$ vs $1490.9$ at $\sigma_{8}=0.811$, $0.172$, best $\sigma_{8}=0.70$ at grid edge [f-s0-00299]; $253$ vs $1740.32$, $\sigma_{8}=0.696\pm0.003$ [f-s0-00151]; crude $z=0.1$--$0.6$ $M\ge6\times10^{14}\,M_{\odot}$ gives $\sigma_{8}=0.722\pm0.003$, $228$ vs $821.6$, $0.278$ [f-s0-00068]. The raw PSZ2 deficit mixes incompleteness with mass scale [f-s0-00068].
* SPT-SZ $M_{500c}\ge5\times10^{14}\,M_{\odot}$: $95$ vs $192.29$ at $\sigma_{8}=0.811$, $0.494$, $\sigma_{8}=0.7605\pm0.0065$ in $0.25\le z\le0.85$ [f-s0-00125]; $104$ vs $211.72$, $0.491$, $\sigma_{8}=0.7632\pm0.0057$ in $0.25$--$1.30$ [f-s0-00129]; $124$ vs $247.3$, $0.501$, $\sigma_{8}=0.7631\pm0.0057$ [f-s0-00146]; SPT-SZ at same $M\ge5\times10^{14}\,M_{\odot}$ gives $\sigma_{8}=0.762\pm0.006$, $104$ vs $211.3$, $0.492$ [f-s0-00180].
* ACT DR6 $M_{500c}\ge5\times10^{14}\,M_{\odot}$: $856$ vs $1611.57$ at $\sigma_{8}=0.811$, $0.531$, $\sigma_{8}=0.7692\pm0.0022$ [f-s0-00393].
* Common $M_{500c}\ge5\times10^{14}\,M_{\odot}$ Planck cosmology ($h=0.674$): SPT-SZ $211.3$ pred vs $104$ obs $0.492$ $\sigma_{8}=0.762\pm0.006$, ACT DR6 $1377$ vs $746$ $0.542$ $\sigma_{8}=0.771\pm0.002$, eRASS1-cosmo $1132$ vs $679$ $0.600$ $\sigma_{8}=0.770\pm0.003$, all within $0.01$ on native scales but with no selection model [f-s0-00559].
* PSZ2 $M\ge6\times10^{14}\,M_{\odot}$ $z=0.05$--$0.7$: $256$ vs $1490.9$, $0.172$, scan edge $\sigma_{8}=0.70$, versus eRASS1 $M\ge4\times10^{14}\,M_{\odot}$ $0.738\pm0.002$ and SPT-SZ $M\ge5\times10^{14}\,M_{\odot}$ $0.763\pm0.006$, ordering tracking $M_{\rm PSZ2}/M_{\rm SPT\rm -SZ}=0.83$ and $M_{\rm eRASS1}/M_{\rm SPT\rm -SZ}=0.95$ albeit with no selection modelled [f-s0-00441].
* Skill-documented reference without selection at $\sigma_{8}=0.8$: SPT-SZ $105/138=0.76$, ACT DR6 $748/897=0.83$, PSZ2 $201/685=0.29$, eRASS1-cosmo $1897/4012=0.47$ [f-s0-00057].
* DES Y6 WaZP depth-limited area stays $4544.7\,\rm deg^{2}$ to $z=0.6$, then $4524.3\,\rm deg^{2}$ at $z=0.6$, $1035.5\,\rm deg^{2}$ at $z=0.85$, $0$ at $z=1.10$, so ${\rm d}N/{\rm d}z$ per ${\rm deg^{2}}$ must use $z$-dependent area [f-s0-00058].

## Lines of work

| thread | members | findings | depth | what it showed |
|---|---|---|---|---|
| T1 | 89 | 378 | 5 | Catalogue ingestion, $z$+$M$ completeness, median $M$/$z$, and SPT-SZ/SPT-ECS/ACT/PSZ2/eRASS1 cross-matches establishing the PSZ2 $\sim0.83$ offset and ACT/SPT/eRASS1 consistency |
| T2 | 1 | 3 | 2 | DES Y6 WaZP footprint and $z$-dependent depth-limited area for per-deg$^{2}$ counts |
| T3 | 1 | 3 | 2 | SPT-SZ 2500 deg$^{2}$ $516$-cluster baseline for counts/profiles |
| T4 | 1 | 2 | 2 | PSZ2 $1093$-cluster analysis sample for Eddington/counts tests |
| T5 | 1 | 2 | 2 | Independent NFW validation of $19$ SPT-SZ WL masses against Dietrich+19 |
| T6 | 3 | 5 | 3 | No-selection Tinker08 PSZ2 prediction vs observed $256$/$1490.9$ at Planck cosmology |
| T7 | 2 | 3 | 2 | Server-recipe expectations for cross-match ratios and ${\rm obs/pred}$ values |
| T8 | 2 | 3 | 2 | eRASS1 $M\ge10^{14}\,M_{\odot}$ selection-function failure diagnostic |
| T9 | 2 | 2 | 2 | Per-area abundance vs $z$ in common bins above $M\ge3\times10^{14}\,M_{\odot}$ |
| T10 | 1 | 3 | 2 | PSZ2 $q\ge6$ completeness threshold steepness $d\ln C/d\ln Y_{500}\approx3$ |
| T11 | 1 | 2 | 2 | Replicated PSZ2 ${\rm obs/pred}=0.172$ no-scatter count comparison |
| T12 | 1 | 2 | 2 | Harmonised eRASS1-cosmo CSV $5012$-cluster sample with $z$/$M$ ranges |
| T13 | 1 | 2 | 2 | Harmonised PSZ2 CSV $1093$-cluster sample with $z$/$M$ ranges |
| T14 | 1 | 2 | 2 | Common-threshold $M\ge5\times10^{14}\,M_{\odot}$ counts across SPT-SZ/ACT/PSZ2/eRASS1 |

## Contested or refuted

The following claims were **not** established as verified findings and are labelled as contested or refuted:

* Direct SPT-SZ $\times$ SPT-ECS $2'$ overlap gives only $2$ common clusters, median $M_{\rm ECS}/M_{\rm SZ}=1.094\pm0.120$, statistically meaningless for a relative scale [f-s0-00019] — contested (disjoint sky).
* eRASS1 cosmology fully redshift-complete claim [f-s0-00028] — contested.
* Planck cosmology PSZ2 ${\rm obs/pred}=0.172$ deficit as Planck hydrostatic bias plus incompleteness with $\sigma_{8}=0.70$ at grid bottom [f-s0-00043] — refuted (11 mismatches in checks).
* eRASS1-cosmo $\times$ PSZ2 $3'$, $|dz|/(1+z)<0.05$, $269$ matches median $0.764\pm0.014$ [f-s0-00054] — contested.
* ACT DR6 median $M_{500}=2.80\times10^{14}\,M_{\odot}$ for the 10040-cluster $z$+$M$ sample [f-s0-00095] — contested.
* eRASS1 no-selection prediction $5088$ at $\sigma_{8}=0.811$ vs $1897$ observed $\sigma_{8}=0.7244\pm0.0017$ [f-s0-00135] — contested.
* ACT-PSZ2 mass ratio redshift dependence and bisector slope $0.727$ [f-s0-00189] — contested.
* PSZ2 $1491$ pred vs $256$ obs $0.172$ $\sigma_{8}=0.70$ edge claims [f-s0-00261] [f-s0-00271] — contested.
* eRASS1-cosmo $5259$ clusters $5012$ with $M_{500}$ harmonised statement [f-s0-00288] — contested.

**Unsettled objection:** $o$-s0-00002 disputes the ACT DR6 median mass: recomputing the median directly from the harmonised CSV `output/m0087/checks/clusters_act_dr6_a91cb2.csv` gives $2.37\times10^{14}\,M_{\odot}$ versus the fetch-tool metadata $2.8012\times10^{14}\,M_{\odot}$ for the same query, attributed to NaN/missing $M_{500}$ handling or `dc1320` vs `a91cb2` harmonisation versions; status replied but not independently resolved.

Calibration: 12 planted false claims, 9 caught, 0 accepted, 3 inconclusive.

## Limitations

* All $\sigma_{8}$ profile values quoted are Poisson statistical errors only from no-selection, no-scatter, no-Eddington Tinker08 comparisons at fixed $\Omega_{m}$, $h$, $n_{s}$; they are diagnostics of incompleteness and native mass scale, not cosmological constraints [f-s0-00068] [f-s0-00125] [f-s0-00146] [f-s0-00151] [f-s0-00393] [f-s0-00147].
* Catalogue masses are survey-native (PSZ2 hydrostatic $M_{SZ}$, eRASS1 X-ray scaling, SPT-SZ Bocquet+19 WL+X-ray $\xi$--mass, ACT DR6 masses) and must not be mixed without a measured bias factor [f-s0-00015] [f-s0-00020].
* Raw PSZ2 $\sigma_{8}$ fits hitting the $0.70$ scan edge provide only a lower edge, not a bounded measurement [f-s0-00061] [f-s0-00147] [f-s0-00299].
* SPT-SZ $19$-cluster WL NFW masses are raw values without the $0.938\pm0.028$ simulation calibration or LSS scatter and statistical intervals only [f-s0-00065] [f-s0-00425].
* eRASS1 threshold scans rising from $\sigma_{8}=0.657$ at $M\ge2\times10^{14}\,M_{\odot}$ to $0.782$ at $M\ge7\times10^{14}\,M_{\odot}$ diagnose flux-limit incompleteness, not a high-$S_{8}$ detection [f-s0-00190] [f-s0-00179].
* PSZ2/eRASS1 matched-pair ratio shows significant $z$-dependence [f-s0-00194] [f-s0-00373]; a single bias factor hides a low-$z$ trend ($N=2$ at $0.8$--$1.2$ not constraining).

## Next experiments

* Re-run $N(>M,z)$ predictions convolving the Tinker08 HMF with each survey’s selection function (PSZ2 $C(Y_{500},\theta_{500})$ grid already available [f-s0-00017]; SPT-SZ $19$-field $\xi_{\rm cut}$ area $2459.39\,\rm deg^{2}$ [f-s0-00127]), mass scatter, and Eddington correction using the measured logarithmic threshold response $d\ln C/d\ln Y_{500}\approx3$ as starting point, then re-profile $\sigma_{8}$ per catalogue on the same bias-corrected scale.
* Reconcile the ACT DR6 median-mass discrepancy via direct CSV median recomputation with explicit NaN handling to resolve $o$-s0-00002 before using ACT as the $3\%$ anchor to SPT-SZ [f-s0-00143] [f-s0-00117].
* Measure the relative mass bias factors with full error propagation including intrinsic scatter: adopt $M_{\rm PSZ2}/M_{\rm SPT\rm -SZ}=0.827\pm0.026$ [f-s0-00142], $M_{\rm PSZ2}/M_{\rm eRASS1}=0.755\pm0.009$ [f-s0-00273], $M_{\rm ACT}/M_{\rm SPT\rm -SZ}=0.968\pm0.012$ [f-s0-00143], $M_{\rm SPT\rm -SZ}/M_{\rm eRASS1}=1.026\pm0.020$ [f-s0-00320] as starting values, and fit a $z$-dependent $M_{\rm PSZ2}/M_{\rm eRASS1}(z)$ model constrained by the $0.71$--$1.0$ trend [f-s0-00194] [f-s0-00373].
* Place DES Y6 WaZP on the $M_{500c}$ scale via richness--mass cross-matches to SPT-SZ/ACT/eRASS1 using the $z$-dependent depth-limited area correction [f-s0-00058], then include WaZP counts per ${\rm deg^{2}}$ in the common-threshold abundance comparison.
