# 50 research questions in HEP and cosmology

Status claims were checked by web search on 2026-12-27 from search-result summaries only; the
papers themselves were not opened. Anything marked "to be checked" must be confirmed by a
literature agent before computing. arXiv numbers are given only where the paper appeared by
title in those search results.

Conventions:
- Tier `MCP` = local MCP servers plus built-in tools (`cmb_bao_scales`, `solve_h0_fixed_theta`,
  `bbn_abundances`, `get_measurement`, `gaussian_tension`, `arxiv_search`, `inspire_search`,
  `python_sandbox`). `public-data` = public data or codes plus the sandbox or a modest node.
  `HPC` = needs ALCF dispatch. The first tag is the primary tier.
- MCP tools are written `server.tool`. Tool names come from `server_tools.json`.
- The sandbox has no network. Public data that no MCP server serves must be staged on disk
  before the run.

| # | Title | Area | Tier |
|---|---|---|---|
| 1 | Which supernovae carry the w0wa preference | Tensions / dark energy | MCP |
| 2 | Inverse distance ladder across SN and BAO sets | Tensions / dark energy | MCP |
| 3 | One feedback amplitude for DES Y6, KiDS-Legacy, HSC Y3 | Tensions / dark energy | MCP, public-data |
| 4 | Calibrator choice in the local H0 | Tensions / dark energy | public-data, MCP |
| 5 | Is phantom crossing required by the data | Tensions / dark energy | HPC, public-data |
| 6 | The primordial helium split and lepton asymmetry | Early universe | MCP |
| 7 | Deuterium baryometer against three CMB experiments | Early universe | MCP |
| 8 | Origin of the upward n_s shift | Early universe | MCP, public-data |
| 9 | Cosmic birefringence and polarization-angle calibration | Early universe | public-data, HPC |
| 10 | A cosmological neutron lifetime | Early universe | MCP |
| 11 | Negative effective neutrino mass: lensing or geometry | Neutrinos | HPC, public-data |
| 12 | Gallium anomaly without a sterile neutrino | Neutrinos | public-data, MCP |
| 13 | Solar versus reactor Delta m^2_21 after JUNO | Neutrinos | public-data |
| 14 | Mass-ordering odds from laboratory plus cosmology | Neutrinos | public-data, MCP |
| 15 | The reactor 5 MeV shoulder | Neutrinos | public-data |
| 16 | The LZ 248 keV event as inelastic dark matter | Dark matter | MCP |
| 17 | keV sterile-neutrino window after XRISM | Dark matter | MCP, public-data |
| 18 | White-dwarf cooling in Gaia DR4 and axions | Dark matter | MCP |
| 19 | Galactic-centre excess: point sources or smooth | Dark matter | HPC, public-data |
| 20 | PBHs from the QCD crossover against subsolar limits | Dark matter | MCP |
| 21 | Magnetic-field systematics in ALP-photon limits | Dark matter | public-data |
| 22 | One SIDM cross-section from dwarfs to clusters | Dark matter | public-data, HPC |
| 23 | R(D), R(D*): SM tension or inconsistent data | Collider / flavour | public-data |
| 24 | b -> s mu mu: charm loops or C9 | Collider / flavour | public-data, HPC |
| 25 | The B -> K nu nu excess in SMEFT and light-particle fits | Collider / flavour | public-data |
| 26 | First-row CKM unitarity | Collider / flavour | public-data |
| 27 | The t-tbar threshold in CMS Open Data | Collider / flavour | HPC, public-data |
| 28 | Global significance of the 95 GeV hints | Collider / flavour | public-data |
| 29 | STAR net-proton C4/C2 against non-critical baselines | QCD / lattice | MCP |
| 30 | QCD equation of state in a nHz gravitational-wave background | QCD / lattice | MCP |
| 31 | Hadronic vacuum polarization: e+e- data against lattice windows | QCD / lattice | public-data |
| 32 | Topological susceptibility at high temperature | QCD / lattice | HPC |
| 33 | Shape of the NANOGrav spectrum | GW / PTA | public-data |
| 34 | Is there a cutoff in the black-hole mass spectrum | GW / PTA | HPC, public-data |
| 35 | Mass-model systematics in spectral-siren H0 | GW / PTA | public-data, HPC |
| 36 | Ringdown overtones in public strain data | GW / PTA | public-data |
| 37 | KM3-230213A against IceCube and Auger | Astroparticle | public-data |
| 38 | The air-shower muon deficit | Astroparticle | HPC, public-data |
| 39 | IceCube tracks against galaxy catalogues | Astroparticle | public-data, MCP |
| 40 | Gas observables against matter-power suppression | LSS / simulations | MCP |
| 41 | Cluster counts across SZ, X-ray and optical catalogues | LSS / simulations | MCP |
| 42 | Small-scale linear power from the Lyman-alpha forest | LSS / simulations | MCP |
| 43 | Inference that survives a change of subgrid model | LSS / simulations | HPC |
| 44 | The quasar number-count dipole | LSS / simulations | public-data |
| 45 | Halo mass function universality in w0wa cosmologies | LSS / simulations | HPC |
| 46 | Prior dependence of the evidence for w0wa | Statistics / ML | HPC, public-data |
| 47 | Do tension metrics agree on real chains | Statistics / ML | MCP |
| 48 | Weakly supervised anomaly search on CMS Open Data | Statistics / ML | HPC |
| 49 | Axion emission spectrum from string networks | Numerical theory | HPC |
| 50 | Gravitational waves from slow first-order transitions | Numerical theory | HPC |

---

## A. Cosmological tensions and dark energy

### 1. Which supernovae carry the w0wa preference  `MCP`
- **Question.** The preference for evolving dark energy from DESI DR2 BAO + CMB + SNe depends on the SN compilation. Which subset of supernovae (redshift range, survey, host mass) moves (w0, wa) away from (-1, 0), and does the same subset do so in every compilation?
- **Why open.** The DES-Dovekie recalibration lowered the DESI DR2 + CMB + DES significance from about 4.2 to about 3.2 sigma (DES reanalysis, 2026). Pantheon+ and Union3 give different values again. No agreed account of the low-redshift sample's role exists.
- **Compute.** Fit flat w0waCDM for each compilation with identical BAO and CMB priors. Repeat with a z_min cut scanned from 0.01 to 0.1, with each low-z survey removed in turn, and with a free low-z/high-z magnitude offset. Record the Delta chi^2 against LCDM each time.
- **Data/tools.** `sn.fetch_sn_sample`, `sn.fit_sn_cosmology`, `sn.compare_sn_samples` (pantheonplus, union3, des5yr, des_dovekie); `galaxy.fetch_bao_measurements`, `galaxy.fit_bao_cosmology` (desi_dr2, with `cmb_prior`).
- **Good result.** A table of Delta chi^2 against cut, and the offset in mag that removes the preference, with its error.
- **Risk.** The compressed CMB prior differs from the full likelihood. Similar leave-out tests are published for DES-SN5YR; the cross-compilation comparison with Dovekie is the new part.

### 2. Inverse distance ladder across SN and BAO sets  `MCP`
- **Question.** With the sound horizon r_d set only by BBN (omega_b from D/H) and the standard N_eff, what H0 does BAO + uncalibrated SNe give for each BAO set (DESI DR2, DESI DR1, eBOSS DR16, BOSS DR12, DES Y6) and each SN compilation? Do the BAO sets agree on Omega_m and H0 r_d among themselves?
- **Why open.** DESI DR2 BAO differ from the CMB at 2.3 sigma in LCDM (DESI DR2 results paper, arXiv:2503.14738) and up to 2.8 sigma against ACT + SPT + Planck (to be checked). Whether one tracer or redshift bin drives this is still argued.
- **Compute.** Fit Omega_m and H0 r_d per BAO set and per tracer. Convert to H0 with r_d from `cmb_bao_scales` at the BBN omega_b. Run leave-one-bin-out fits. Compute the r_d that SH0ES would need.
- **Data/tools.** `galaxy.fetch_bao_measurements`, `galaxy.compare_bao_surveys`, `galaxy.fit_bao_cosmology`, `galaxy.fetch_des_y6_bao_likelihood`; `bbn.fit_bbn_baryon_density`; `cmb_bao_scales`, `solve_h0_fixed_theta`, `gaussian_tension`.
- **Good result.** H0 with error for each of the 20 combinations, and the single bin whose removal changes the BAO-CMB difference most.
- **Risk.** Much of this is in the DESI papers. The value is the uniform treatment across surveys and SN sets.

### 3. One feedback amplitude for DES Y6, KiDS-Legacy, HSC Y3  `MCP, public-data`
- **Question.** DES Y6 3x2pt is low in S8 against the CMB (about 2.6 sigma along S8, 1.8 sigma in full parameter space; S8 = 0.789 +/- 0.012 as quoted in 2026 papers), while KiDS-Legacy agrees with Planck. Can a single baryonic-feedback amplitude and a common treatment of scale cuts make the three shear surveys mutually consistent, and where does that leave S8?
- **Why open.** Surveys use different scale cuts, intrinsic-alignment models and n(z) calibrations. The 2026 reviews still report a split between DES and KiDS.
- **Compute.** Compare published chains in the S8-Omega_m plane. Predict xi+/- for each survey's n(z) at a common cosmology with and without a baryon boost, and compute the chi^2 against each data vector as a function of feedback amplitude.
- **Data/tools.** `wl.fetch_wl_chain`, `wl.fetch_des_y6_chain`, `wl.analyze_wl_chain`, `wl.fetch_wl_datavector`, `wl.predict_shear_correlation`, `wl.compare_s8_with_published` (des_y3, des_y6, hsc_y3, kids_1000, kids_legacy); `desc.ccl_baryon_boost`.
- **Good result.** The feedback amplitude each survey prefers at fixed Planck cosmology, and whether the three intervals overlap.
- **Risk.** Fixed-cosmology chi^2 ignores nuisance marginalisation. Joint DES + KiDS reanalyses exist for earlier releases.

### 4. Calibrator choice in the local H0  `public-data, MCP`
- **Question.** SH0ES Cepheids give H0 near 73 (73.17 +/- 0.86 quoted in 2025); CCHP's JWST + HST TRGB/JAGB analysis gives 70.39. For hosts with distances from more than one method, how much of the difference comes from the distances themselves, from which hosts are included, and from the SN sample placed on top?
- **Why open.** Both groups maintain their results. A SH0ES paper attributes the JWST subsample differences to sample selection; CCHP disagrees.
- **Compute.** Assemble published host distance moduli per method. Compare them host by host. Recompute H0 with every calibrator set applied to one common Hubble-flow SN sample and one standardisation, with bootstrap over hosts.
- **Data/tools.** Published SH0ES and CCHP distance tables (staged); `sn.fetch_sn_sample`, `sn.fetch_sn_salt2_params`, `sn.standardize_sn_salt2` (pantheonplus); sandbox.
- **Good result.** A decomposition of the H0 difference in km/s/Mpc into distance, host-selection and SN-sample terms, with errors.
- **Risk.** Several such decompositions are published. The latest JWST tables may not all be public (to be checked).

### 5. Is phantom crossing required by the data  `HPC, public-data`
- **Question.** The CPL fit to DESI DR2 + CMB + SNe implies w crossing -1. In a non-parametric reconstruction of w(z) or of the dark-energy density, does any data combination require the crossing, or is it produced by the two-parameter form?
- **Why open.** Binned and Gaussian-process reconstructions in the literature disagree on the significance of the crossing, and the answer depends on the SN compilation (see question 1).
- **Compute.** Run MCMC with full CMB likelihoods (Planck, ACT DR6, SPT-3G D1), DESI DR2 BAO and each SN set, for binned w(z), a density-spline model, and thawing-quintessence priors that forbid crossing. Compare the best chi^2 with and without crossing.
- **Data/tools.** Public likelihoods through Cobaya or CosmoSIS with CAMB at ALCF; `sn` and `galaxy` servers for data cross-checks; `cmb.fetch_cmb_chain` for baselines.
- **Good result.** Delta chi^2 between the best non-crossing model and the best free model, for each SN set, with the effective number of extra parameters.
- **Risk.** The DESI collaboration has published its own reconstructions; a DR2 update may already contain this exact test (to be checked).

## B. Early universe, BBN, inflation

### 6. The primordial helium split and lepton asymmetry  `MCP`
- **Question.** EMPRESS reported a low primordial helium fraction (Y_p = 0.2370 +0.0034/-0.0033 in 2022; a "moderately low" update in EMPRESS XV, arXiv:2506.24050, with xi_e near 0.05). A 2026 determination by Aver et al. is quoted at 0.2458 +/- 0.0013 (to be checked). Which combination of Delta N_eff, neutron lifetime and electron-neutrino degeneracy fits each Y_p together with D/H and the CMB omega_b?
- **Why open.** The two helium determinations disagree, and a non-zero lepton asymmetry would be new physics.
- **Compute.** Scan (omega_b, Delta N_eff, tau_n) against D/H and each Y_p. Add xi_e in the sandbox through the neutron-to-proton ratio rescaling, labelled approximate, and check it against published response coefficients.
- **Data/tools.** `bbn.compute_bbn_abundances`, `bbn.scan_bbn_grid`, `bbn.fit_bbn_baryon_density`; `get_measurement`; sandbox.
- **Good result.** The best-fit xi_e with error for each Y_p, and the Delta N_eff that would be needed in its place.
- **Risk.** The bbn server has no lepton-asymmetry input. EMPRESS and others have published xi_e fits; the new part is the two-dataset comparison with one code.

### 7. Deuterium baryometer against three CMB experiments  `MCP`
- **Question.** Does the baryon density from primordial D/H agree equally well with omega_b from Planck, from ACT DR6 and from SPT-3G D1? If not, what change in the d(d,n)3He and d(d,p)3H rates would restore agreement?
- **Why open.** Predicted D/H depends on d+d rates that different groups evaluate differently, and the level of BBN-CMB agreement has been disputed for that reason. Ground-based CMB data now give omega_b independently of Planck.
- **Compute.** Fit omega_b from D/H. Extract omega_b posteriors from each public chain. Compute pairwise tensions. Express any offset as an equivalent rate rescaling using published sensitivity coefficients.
- **Data/tools.** `bbn.fit_bbn_baryon_density`, `bbn.scan_bbn_parameter`; `cmb.fetch_cmb_chain`, `cmb.analyze_chain` (planck_pr3_chains, act_dr6_chains; SPT-3G D1 chains if served, to be checked); `gaussian_tension`.
- **Good result.** Three tension values and the rate shift in percent with its error, set against the quoted nuclear uncertainty.
- **Risk.** An earlier swarm trial found PRIMAT and PRyMordial D/H differing by only 0.12 sigma, so the answer may be a clean null. The server exposes no rate knobs.

### 8. Origin of the upward n_s shift  `MCP, public-data`
- **Question.** Combining CMB data with DESI BAO raises n_s (0.9743 +/- 0.0034 for Planck + ACT + lensing + BAO; 0.9679 +/- 0.0033 rising to 0.9726 +/- 0.0028 for ACT + SPT + Planck with DESI DR2, as quoted in 2025-26 papers). This puts Starobinsky and Higgs inflation near the 2 sigma edge. Is the shift information about inflation or a by-product of the BAO-CMB mismatch in Omega_m?
- **Why open.** A 2025 preprint (arXiv:2512.05108) attributes the shift to the BAO-CMB tension. Model builders are treating it as a signal.
- **Compute.** Importance-weight public CMB chains by BAO likelihoods from each survey. Measure the n_s-Omega_m degeneracy slope per experiment. Repeat with chains that free w0wa or the neutrino mass, where available.
- **Data/tools.** `cmb.fetch_cmb_chain`, `cmb.analyze_chain`, `cmb.plot_triangle`; `galaxy.fetch_bao_measurements`; sandbox.
- **Good result.** The n_s shift per unit Omega_m shift for each experiment, and n_s once the BAO-CMB mismatch is absorbed by a late-time parameter.
- **Risk.** Importance weighting fails if chains are sparse in the BAO-preferred region. Extended-model chains may not be public.

### 9. Cosmic birefringence and polarization-angle calibration  `public-data, HPC`
- **Question.** Isotropic birefringence is reported at beta = 0.215 +/- 0.074 deg from ACT DR6 alone (arXiv:2509.13654) and 0.277 +/- 0.057 deg from ACT + Planck (arXiv:2608.06480). A December 2026 preprint (arXiv:2612.13768) argues the result depends on angle calibration. How does beta change under each calibration choice applied uniformly to public maps?
- **Why open.** The significance ranges from below 3 to nearly 5 sigma depending on how miscalibration angles are separated from beta using Galactic foreground EB.
- **Compute.** Estimate EB and TB spectra per frequency from public maps. Fit beta and per-channel angles under several dust-EB models and masks. Validate on simulations with known beta.
- **Data/tools.** `cmb.fetch_cmb_map`, `cmb.measure_cmb_power_spectrum` (planck_pr3_maps); `desc.namaster_compute_cls`, `desc.namaster_mask_properties`; Planck PR4 and ACT DR6 maps staged at ALCF.
- **Good result.** beta with error for each calibration scheme in one table, and the dust-EB amplitude that would bring beta to zero.
- **Risk.** Collaboration-level systematics (beams, leakage) are not reproducible from public products. PR4 maps are not in the cmb server.

### 10. A cosmological neutron lifetime  `MCP`
- **Question.** Beam (proton-counting) experiments average 888.1 +/- 2.0 s and bottle experiments 877.8 +/- 0.3 s; the J-PARC electron-counting beam result, 877.2 +/- 1.7 +4.0/-3.6 s (arXiv:2412.19519), sides with the bottles. What neutron lifetime do BBN and the CMB give with no laboratory input, and can current helium data separate the two values?
- **Why open.** The laboratory discrepancy is unresolved. The helium error has shrunk enough (if the 2026 Aver value holds) that cosmology may now have an opinion.
- **Compute.** Fit tau_n from Y_p and D/H with omega_b from D/H or from the CMB, for each Y_p determination, marginalising over Delta N_eff. Add the CMB damping-tail constraint on Y_p from public chains.
- **Data/tools.** `bbn.scan_bbn_grid`, `bbn.compute_bbn_abundances` (tau_n_s input); `cmb.fetch_cmb_chain`, `cmb.analyze_chain`; `gaussian_tension`.
- **Good result.** tau_n with its 1 sigma error for each helium dataset, and the preference in sigma between 878 and 888 s.
- **Risk.** The result inherits the helium dispute of question 6. The earlier trial already measured the effect of tau_n on Delta N_eff; this is the inverse problem.

## C. Neutrinos

### 11. Negative effective neutrino mass: lensing or geometry  `HPC, public-data`
- **Question.** DESI DR2 + CMB gives a 95% limit on the neutrino mass sum of 0.064 eV in LCDM, and fits that allow an effective negative mass peak below zero, about 3 sigma from the oscillation minimum (DESI DR2 neutrino paper). Which part of the data produces this: the CMB lensing amplitude, the BAO preference for low Omega_m, or the low-l polarization?
- **Why open.** Explanations in terms of dark energy, residual lensing excess and optical-depth priors all remain in play, and the answer changes with the CMB likelihood used.
- **Compute.** Profile likelihoods in an effective mass parameter with lensing, geometry and primary-CMB effects given separate mass parameters. Repeat for Planck PR3 and PR4 likelihoods, ACT DR6, SPT-3G D1, with and without a free lensing amplitude and with a widened tau prior.
- **Data/tools.** Public likelihoods with CAMB at ALCF; `cmb_bao_scales` for scoping; `cmb.fetch_cmb_spectrum` (act_dr6_lensing, planck_pr3_lensing, spt3g_d1_lensing); `galaxy.fetch_bao_measurements`.
- **Good result.** The preferred effective mass with error from each data component separately.
- **Risk.** Split-parameter analyses of this kind exist for DR1 and partly for DR2. Frequentist DR2 profiles are published.

### 12. Gallium anomaly without a sterile neutrino  `public-data, MCP`
- **Question.** The gallium source experiments, including BEST, see a deficit of about 20%. KATRIN's 2026 result is reported to exclude the sterile-neutrino best fit at 96.6% confidence, and an earlier swarm trial found that point excluded by BBN for standard cosmology. Which non-oscillation explanation (capture cross-section, excited-state contributions, source activity, 71Ge half-life, extraction efficiency) can account for the full deficit within its own uncertainty?
- **Why open.** No single conventional explanation has been shown to be sufficient, and the sterile interpretation conflicts with reactor, solar, KATRIN and cosmological data.
- **Compute.** Build the likelihood of the six gallium measurements with explicit nuisance parameters for each candidate explanation, using priors from the nuclear literature. Find the pull each needs. Repeat with a sterile neutrino restricted to the region KATRIN and reactors allow.
- **Data/tools.** Published GALLEX, SAGE and BEST ratios (staged); `sbbn.check_sterile_nu_sbl_anomaly`, `sbbn.predict_sterile_nu_grid` for the cosmological check; sandbox.
- **Good result.** The required shift of each nuisance in units of its prior width, and the best combined chi^2 without oscillations.
- **Risk.** A 2026 reanalysis of the cross-section with improved wave functions exists (to be checked). Priors on source activity are partly judgement.

### 13. Solar versus reactor Delta m^2_21 after JUNO  `public-data`
- **Question.** JUNO's first data give Delta m^2_21 = (7.50 +/- 0.12) x 10^-5 eV^2 and sin^2 theta_12 = 0.3092 +/- 0.0087 (arXiv:2511.14593). Solar experiments have preferred a lower mass splitting at about 1.5 sigma. With the reactor value now this precise, how large a non-standard matter effect do the solar day-night asymmetry and the low-energy spectral shape allow or prefer?
- **Why open.** JUNO removes the reactor-side uncertainty, so any remaining difference must come from the solar data or from matter effects. Whether global-fit groups have completed this update is to be checked.
- **Compute.** Compute solar survival probabilities with a standard solar model and Earth-matter regeneration. Fit published Super-Kamiokande, SNO and Borexino results with the JUNO values as priors, adding NSI parameters.
- **Data/tools.** Published solar spectra, day-night values and NuFIT chi^2 tables (staged); sandbox.
- **Good result.** The solar-only Delta m^2_21 against JUNO in sigma, and 90% intervals on the NSI parameters.
- **Risk.** Public solar data are binned summaries, not full likelihoods. NuFIT or another group may have published the same fit.

### 14. Mass-ordering odds from laboratory plus cosmology  `public-data, MCP`
- **Question.** The T2K + NOvA joint analysis shows no significant ordering preference; a 2026 JUNO preprint is reported to favour normal ordering at about 2 sigma (to be checked); cosmological mass limits sit close to the inverted-ordering minimum. What are the combined odds, and how far do they move with the neutrino-mass prior and with the dark-energy model?
- **Why open.** Published odds from cosmology range from weak to strong according to the prior on the lightest mass, and the cosmological limit weakens to about 0.16 eV in w0waCDM.
- **Compute.** Build the mass-sum likelihood from DESI DR2 + CMB in LCDM and in w0waCDM. Combine it with oscillation chi^2 tables under three standard priors. Report Bayes factors and a prior-free frequentist statistic.
- **Data/tools.** NuFIT tables (staged); `galaxy.fetch_bao_measurements`, `cmb.fetch_cmb_chain`; `cmb_bao_scales`; sandbox.
- **Good result.** A table of odds by prior and dark-energy model, stating whether any entry exceeds 3 sigma equivalent.
- **Risk.** Prior dependence is well known; the contribution is the update with JUNO and DR2. A proper mass-sum likelihood may need the MCMC of question 11.

### 15. The reactor 5 MeV shoulder  `public-data`
- **Question.** Reactor antineutrino spectra show an excess near 5 MeV prompt energy relative to conversion-method predictions. Using current nuclear databases and total-absorption gamma-spectroscopy results, which fission products and which fuel isotope does a summation calculation hold responsible, and does it also reproduce the measured fuel-evolution slope?
- **Why open.** The flux deficit has largely been attributed to the 235U prediction, but the spectral shoulder has no accepted origin. HEU and LEU measurements constrain the isotope assignment differently.
- **Compute.** Run a summation calculation from public fission yields and decay data with uncertainty propagation. Compare with unfolded Daya Bay, RENO, PROSPECT and STEREO spectra. Rank nuclides by contribution in the 5-7 MeV antineutrino window.
- **Data/tools.** ENDF/JEFF fission yields, ENSDF decay data, published unfolded spectra from HEPData or supplementary files (all staged); sandbox.
- **Good result.** The fraction of the shoulder explained, with error, and a ranked list of the ten nuclides whose data matter most.
- **Risk.** Summation groups have published similar rankings; database versions decide whether anything is new. Forbidden-transition shape factors are a large unknown.

## D. Dark matter

### 16. The LZ 248 keV event as inelastic dark matter  `MCP`
- **Question.** LZ reported a nuclear-recoil candidate at 248 +/- 23 +/- 23 keV with 3.4 sigma local and 2.6 sigma global significance (as quoted in September-October 2026 papers; to be checked against the LZ publication). Is there a region of mass, splitting and cross-section that gives the event, the correct relic density, and no events in the higher-energy sideband, once halo uncertainties are included?
- **Why open.** The thermal higgsino near 1.1 TeV with a splitting of 350-380 keV is supported by some papers and disputed by others on sideband (arXiv:2609.04175) and solar-capture grounds.
- **Compute.** Scan the splitting and mass. Compute the recoil spectrum in the LZ window and above it for a range of escape and circular velocities. Check relic density, indirect and CMB limits. Compute the Poisson probability of one event in the window and none above.
- **Data/tools.** `idm.predict_recoil`, `idm.scan_mass_splitting`, `idm.compute_relic_density`, `idm.check_all_constraints`, `idm.predict_annual_modulation`; sandbox.
- **Good result.** The allowed region with a joint p-value, or a statement that none exists for escape velocity below a stated value.
- **Risk.** The server uses analytic rates and an approximate LZ exposure. The solar-capture bound is not in the server.

### 17. keV sterile-neutrino window after XRISM  `MCP, public-data`
- **Question.** XRISM's stack of ten clusters (3.75 Ms) finds no unidentified line and limits a 3.5 keV line more tightly than Hitomi, though still above the originally claimed flux (arXiv:2510.24560). A public-archive search reports a weak residual at 3.53 keV, 2-2.5 sigma global. After these X-ray limits, structure-formation limits and the relic-density requirement, what remains of the resonantly produced sterile-neutrino region?
- **Why open.** The line's status is unsettled and the remaining window depends on the lepton asymmetry and on how free-streaming limits are translated between production mechanisms.
- **Compute.** Scan mass and mixing for non-resonant and resonant production over a grid of lepton asymmetries. Apply X-ray limits per target and a free-streaming limit from published Lyman-alpha and satellite-count bounds, with the translation made explicit.
- **Data/tools.** `sbbn.scan_sterile_nu_parameters`, `sbbn.predict_sterile_nu_grid`, `sbbn.predict_sterile_nu_xray_line`, `sbbn.plot_sterile_nu_exclusion`; published XRISM limits (staged).
- **Good result.** The surviving area in the mass-mixing plane, and whether 7.1 keV at the claimed mixing lies inside it.
- **Risk.** The server's resonant-production treatment is heuristic and its X-ray tables are NuSTAR and XMM only.

### 18. White-dwarf cooling in Gaia DR4 and axions  `MCP`
- **Question.** Earlier white-dwarf luminosity functions gave weak hints of extra cooling consistent with an axion-electron coupling near 10^-13. Does the Gaia DR4 100 pc white-dwarf sample, released on 2 December 2026, strengthen or remove the hint once crystallisation, the star-formation history and the sample's kinematic populations are accounted for?
- **Why open.** The hint is at the 1-2 sigma level and competes with cooling delays from crystallisation and 22Ne settling. DR4 is new and no settled analysis exists yet (to be checked).
- **Compute.** Build the white-dwarf luminosity function with completeness from parallax and magnitude limits. Split it by tangential velocity into thin-disc, thick-disc and halo. Fit cooling models from public tracks with and without an axion term proportional to the coupling squared.
- **Data/tools.** `gaia.fetch_gaia_sample` (dr4), `gaia.apply_gaia_quality_filters`, `gaia.plot_white_dwarfs`, `gaia.plot_gaia_luminosity_function`, `gaia.plot_kinematics_cmd`; public cooling tracks (staged); sandbox.
- **Good result.** A 95% upper limit or a best-fit value of the coupling with error, and its change between kinematic subsamples.
- **Risk.** Model atmospheres and the star-formation history dominate the error. The server gives astrometry and photometry only, with no spectral types.

### 19. Galactic-centre excess: point sources or smooth  `HPC, public-data`
- **Question.** The Fermi-LAT GeV excess is attributed either to dark-matter annihilation or to unresolved millisecond pulsars. A 2026 analysis that adds energy information finds the inferred point sources so faint that the emission cannot be told apart from smooth; other 2026 work favours pulsars. Does that conclusion hold when the diffuse-emission model is varied?
- **Why open.** Photon-statistics methods are known to be biased by mismodelled diffuse emission, and the two interpretations remain unresolved.
- **Compute.** Run simulation-based inference on Fermi-LAT counts in the inner Galaxy with several diffuse models, with a bulge-shaped and an NFW-squared template, and with point-source populations of varying luminosity function. Test on injected signals.
- **Data/tools.** Fermi-LAT public photon data and Fermitools; public diffuse models; neural SBI training on ALCF GPUs.
- **Good result.** The posterior for the point-source flux fraction under each diffuse model, and the spread between them.
- **Risk.** The diffuse models may all share one flaw. Training cost is large; the published network may not be reproducible from public material.

### 20. PBHs from the QCD crossover against subsolar limits  `MCP`
- **Question.** The dip in the sound speed at the QCD crossover lowers the collapse threshold and should produce a peak in the primordial-black-hole mass function near a solar mass, with a shoulder below. Given the lattice equation of state, what is the largest PBH dark-matter fraction compatible with the LIGO O4a and O4b subsolar searches (local fraction below about 0.5% at 0.4 solar masses, arXiv:2602.12115) for a nearly scale-invariant curvature spectrum?
- **Why open.** Predictions depend on the threshold prescription, on the non-linear relation between curvature and density, and on merger-rate modelling.
- **Compute.** Take w(T) and the sound speed from the lattice equation of state. Compute the threshold and the mass function for two published prescriptions. Convert to merger rates with and without binary suppression. Compare with the subsolar limits.
- **Data/tools.** `lattice.compute_qcd_eos`, `lattice.compute_hrg_thermodynamics` (below 130 MeV); published O4 limits (staged); sandbox.
- **Good result.** The maximum fraction with a range that spans the prescriptions, and the ratio of abundances at 0.5 and 1 solar mass.
- **Risk.** The lattice parameterisation covers 130-400 MeV and carries no uncertainties. Similar calculations with older limits are published.

### 21. Magnetic-field systematics in ALP-photon limits  `public-data`
- **Question.** The strongest limits on axion-like-particle couplings to photons at neV masses come from the absence of spectral irregularities in gamma-ray and X-ray spectra of sources in galaxy clusters, notably NGC 1275. By how much do the limits weaken across the range of intracluster magnetic-field models allowed by Faraday-rotation data?
- **Why open.** Published critiques argue that a purely turbulent field overstates the conversion probability and that a regular component changes the limit several-fold. No agreed field model exists.
- **Compute.** Solve the photon-ALP mixing equations through ensembles of field realisations for several field models, each constrained by published rotation measures. Fit the public Fermi-LAT spectrum of NGC 1275. Derive the limit for each model.
- **Data/tools.** Fermi-LAT public data, published Perseus rotation-measure and density profiles (staged); sandbox, or a modest node for the ensembles.
- **Good result.** The 95% coupling limit at 1 neV for each field model, and the ratio of the weakest to the strongest.
- **Risk.** Rotation-measure data for Perseus are sparse. The likely outcome confirms published critiques in more detail.

### 22. One SIDM cross-section from dwarfs to clusters  `public-data, HPC`
- **Question.** Can one velocity-dependent self-interaction cross-section account for the spread of dwarf-galaxy rotation curves, the dense Milky Way satellites (through core collapse) and cluster-scale limits together, or do the three demand incompatible values?
- **Why open.** Large cross-sections at low velocity are invoked for the dwarfs, but whether the same model survives cluster limits and gives the right collapsed fraction is disputed. Baryonic feedback is the competing explanation.
- **Compute.** Fit SPARC rotation curves with an isothermal Jeans model plus a calibrated gravothermal-collapse time. Compute the predicted collapsed fraction of satellites. Compare the cross-section at cluster velocities with published limits. Run a hierarchical fit over galaxies on HPC.
- **Data/tools.** SPARC public rotation curves, published satellite central densities and cluster limits (staged); sandbox for single galaxies, ALCF for the hierarchical fit.
- **Good result.** The cross-section per unit mass at 30 and at 1000 km/s with errors, and a goodness-of-fit that decides whether one curve fits all three.
- **Risk.** The Jeans model is approximate where baryons dominate. Comparable fits are published; the collapse-time calibration is the weak link.

## E. Collider and flavour physics

### 23. R(D), R(D*): SM tension or inconsistent data  `public-data`
- **Question.** The HFLAV average for ICHEP 2026, with a preliminary BaBar result included, is reported with chi^2/dof = 33.4/17 and a Standard Model compatibility of about 2 sigma, against about 3.1 sigma in the previous average (all to be checked on the HFLAV page). How much of the remaining tension survives an average that allows for inconsistent inputs?
- **Why open.** A poor chi^2 means the naive error is too small. A December 2026 preprint (arXiv:2612.02076) raises the same point. The answer decides whether a lepton-universality anomaly remains.
- **Compute.** Rebuild the average from published values and correlations. Apply a PDG-style scale factor, a hierarchical model with one extra systematic per experiment or per tag method, and leave-one-out fits. Recompute the significance under each.
- **Data/tools.** HFLAV tables, HEPData records, FLAG form-factor averages (staged); sandbox.
- **Good result.** The significance under each averaging scheme, and the experiment or method contributing most to the chi^2.
- **Risk.** Correlations between measurements are only partly public. The cited preprint may already answer this.

### 24. b -> s mu mu: charm loops or C9  `public-data, HPC`
- **Question.** Branching fractions and angular observables in b -> s mu mu decays lie below Standard Model predictions and fits prefer a negative shift in C9. Do the data prefer a shift that is constant in q^2 and in helicity, as a short-distance effect must be, or one that varies as charm loops would?
- **Why open.** Significance depends entirely on the assumed size of non-local charm contributions. A 2026 LHCb amplitude analysis of B+ -> K+ mu mu is reported to find Wilson coefficients compatible with the SM (to be checked).
- **Compute.** Fit binned LHCb and CMS observables with a C9 shift given freedom per q^2 bin and per helicity amplitude, with form factors from lattice and light-cone sum rules. Compare the constant-shift hypothesis with the free one.
- **Data/tools.** HEPData records for B -> K(*) mu mu and Bs -> phi mu mu; public codes flavio or EOS at ALCF for the global fit.
- **Good result.** A p-value for q^2 independence of the shift, and the fitted slope with error.
- **Risk.** Several theory groups have run this test on earlier data. The fit depends on which form-factor set is used.

### 25. The B -> K nu nu excess in SMEFT and light-particle fits  `public-data`
- **Question.** Belle II's evidence for B+ -> K+ nu nu lies about 2.7 sigma above the Standard Model. Using the public model-agnostic likelihood, which explanations fit the q^2 distribution and also respect B -> K* nu nu limits, b -> s l l data and B -> K + invisible searches: heavy new physics in vector or scalar operators, or a light invisible particle?
- **Why open.** The excess is unconfirmed, and the q^2 shape is reported to favour a two-body or scalar-like contribution over a rescaled SM. Whether Belle II has updated the result is to be checked.
- **Compute.** Reweight the public likelihood for each operator and for a two-body decay with free mass. Add the other constraints. Compare models by profile likelihood.
- **Data/tools.** Belle II public likelihood (HEPData, staged), BaBar and Belle limits; sandbox.
- **Good result.** The best-fit mass and branching fraction of the light-particle model, and its Delta chi^2 against the best heavy-operator fit.
- **Risk.** At least one 2026 paper has used the same likelihood for a light boson. Novelty depends on the combination with other channels.

### 26. First-row CKM unitarity  `public-data`
- **Question.** Determinations of V_ud and V_us give a first-row unitarity deficit of 1 to 3 sigma depending on the inputs (2026 lattice proceedings). Is there a consistent set of inputs under which the deficit vanishes, or does a right-handed-current fit to K_l2, K_l3, pion, neutron and superallowed nuclear decays do better?
- **Why open.** The answer depends on nuclear-structure corrections to superallowed decays, on the neutron lifetime and axial coupling, and on the kaon form factor. These inputs disagree at about the same level as the deficit.
- **Compute.** Assemble all inputs with their correlations. Fit V_ud and V_us under the SM and with right-handed couplings in the non-strange and strange sectors. Repeat for each choice of neutron lifetime and each radiative-correction evaluation.
- **Data/tools.** PDG, FLAG averages, published radiative-correction values (staged); sandbox; `gaussian_tension`.
- **Good result.** The unitarity deficit with error for each input set, and the Delta chi^2 gained by right-handed currents.
- **Risk.** Fits of this kind are published regularly. Value comes from 2026 inputs and from making the dependence on each input explicit.

### 27. The t-tbar threshold in CMS Open Data  `HPC, public-data`
- **Question.** CMS and ATLAS see an excess at the top-pair threshold consistent with a colour-singlet pseudoscalar quasi-bound state (CMS 8.8 +1.2/-1.4 pb; ATLAS 9.0 +/- 1.3 pb, 7.7 sigma). Can an independent analysis of public CMS dilepton data separate a toponium-like contribution from threshold mismodelling in fixed-order plus parton-shower predictions, using spin-correlation observables?
- **Why open.** The excess is established, but its cross-section relative to NRQCD expectations and the adequacy of the simplified signal model are debated.
- **Compute.** Process Run 2 dilepton NanoAOD. Reconstruct the top-pair mass and the spin observables. Fit templates for continuum production, a simplified pseudoscalar and an NRQCD-reweighted threshold, with systematics from public scale factors.
- **Data/tools.** CERN Open Data CMS NanoAOD and simulation (which years are public is to be checked); coffea-style processing at ALCF.
- **Good result.** A threshold cross-section with error, and a likelihood ratio between the two signal shapes.
- **Risk.** Open-data luminosity and calibrations may be insufficient for a meaningful measurement. Suitable public signal simulation may not exist.

### 28. Global significance of the 95 GeV hints  `public-data`
- **Question.** CMS reports a 2.9 sigma local diphoton excess at 95.4 GeV; a combined ATLAS + CMS local significance of 3.1 sigma is quoted, with a CMS ditau excess near 2.6 sigma and the older LEP b-bbar excess. What is the global significance once the look-elsewhere effect across channels and mass ranges is treated consistently, and are the signal strengths compatible with one scalar?
- **Why open.** Theory papers add local significances. No collaboration combination across channels exists, and the mass resolutions differ widely.
- **Compute.** Digitise or download observed and expected limits for each channel. Reconstruct approximate likelihoods as functions of mass. Compute the trials factor with Gaussian-process toys. Fit a common mass and the signal-strength ratios.
- **Data/tools.** HEPData records and published limit curves (staged); sandbox.
- **Good result.** A global significance, and a p-value for the single-scalar hypothesis.
- **Risk.** Likelihoods rebuilt from limit bands are approximate. A phenomenology paper may have done part of this.

## F. QCD and lattice

### 29. STAR net-proton C4/C2 against non-critical baselines  `MCP`
- **Question.** STAR's Beam Energy Scan II reports that net-proton C4/C2 in central Au+Au collisions has a minimum near 19.6 GeV relative to non-critical baselines (arXiv:2504.00817). How much of that minimum remains when the baseline is a hadron resonance gas corrected for global baryon conservation, quantum statistics, excluded volume and the proton acceptance?
- **Why open.** The significance of the dip depends on the baseline, and no dynamical model with a critical point has been fitted. Rapidity-scan results suggest any critical point lies at higher baryon chemical potential.
- **Compute.** Compute hadron-resonance-gas susceptibilities along the freeze-out curve. Apply the corrections in the sandbox. Compare with published cumulant ratios at each energy and compute the residual and its significance.
- **Data/tools.** `lattice.compute_hrg_baryon_cumulants` (muB/T up to 2.5), `lattice.compute_hrg_thermodynamics`; STAR tables from HEPData (staged); sandbox.
- **Good result.** The residual of C4/C2 from the baseline at each energy with its error, and the significance of a non-monotonic term.
- **Risk.** The server's Boltzmann gas gives chi4/chi2 = 1 exactly, so every correction must be built by the agents. Theory groups have published similar baselines.

### 30. QCD equation of state in a nHz gravitational-wave background  `MCP`
- **Question.** A primordial gravitational-wave background that enters the horizon near the QCD crossover carries a step and a dip at nanohertz frequencies set by the equation of state. Given the lattice equation of state and its uncertainty, how large is the distortion across the NANOGrav band, and could the 15-year spectrum distinguish it from a pure power law?
- **Why open.** If the PTA signal has a cosmological component, the QCD feature is a prediction with no free parameters. Whether present data can test it has not been settled.
- **Compute.** Derive effective energy and entropy degrees of freedom across the crossover, joining the hadron gas, the lattice range and perturbative QCD above 400 MeV. Compute the transfer function for a scale-invariant and for a blue-tilted primordial spectrum. Fit the public free-spectrum posteriors.
- **Data/tools.** `lattice.compute_qcd_eos`, `lattice.compute_hrg_thermodynamics`, `lattice.plot_qcd_speed_of_sound`; NANOGrav 15-year free-spectrum posteriors (staged); sandbox.
- **Good result.** The fractional change in the energy spectrum across 2-30 nHz with an error band, and the Bayes factor against a featureless power law.
- **Risk.** The effect is tens of percent and data errors are larger, so a null with a forecast for longer data sets is likely. The transfer function itself is published.

### 31. Hadronic vacuum polarization: e+e- data against lattice windows  `public-data`
- **Question.** The 2025 white paper takes the leading hadronic vacuum polarization from lattice QCD alone because the e+e- to pi+pi- data sets (KLOE, BaBar, CMD-3 and others) scatter too much to average. In which energy range, and in which Euclidean time window, do the data sets differ from each other and from the lattice, and does the proposed rho-gamma mixing correction remove the difference?
- **Why open.** Experiment now agrees with the lattice-based prediction, but the reason dispersive and lattice values differ is not understood. A January 2026 single-author paper credits rho-gamma mixing.
- **Compute.** Integrate each public two-pion cross-section with the short, intermediate and long-distance window kernels, propagating covariances. Compare each with published lattice window values. Apply the mixing correction and repeat.
- **Data/tools.** HEPData cross-sections with covariance matrices, published lattice window results (staged); sandbox.
- **Good result.** The window contributions per experiment with errors, and the energy interval that holds most of the disagreement.
- **Risk.** Theory groups have published window comparisons. Radiative-correction differences between experiments cannot be redone from public data.

### 32. Topological susceptibility at high temperature  `HPC`
- **Question.** The QCD topological susceptibility above the crossover sets the temperature-dependent axion mass and so the misalignment relic density. Lattice results have disagreed on its power-law fall-off below about 500 MeV, and direct sampling fails at high temperature because of topological freezing (current status to be checked). Do independent methods agree in a controlled setting?
- **Why open.** The exponent feeds directly into the axion dark-matter mass prediction, and each method (reweighting, fixed-sector integration, gradient flow) has its own systematics.
- **Compute.** Generate SU(3) pure-gauge ensembles at several temperatures and lattice spacings. Measure the susceptibility with gradient flow and with a fixed-sector method. Extrapolate to the continuum and fit the exponent. If budget allows, repeat on a small dynamical-fermion ensemble with a public code.
- **Data/tools.** Public lattice codes (Grid, SIMULATeQCD or the MILC code) on ALCF GPUs; `lattice.compute_qcd_eos` only for temperature-scale context.
- **Good result.** The continuum exponent with error from each method, and their difference.
- **Risk.** Pure gauge is well studied and the open issue is in full QCD, which may be out of reach. This is the entry most likely to reproduce known results.

## G. Gravitational waves and pulsar timing

### 33. Shape of the NANOGrav spectrum  `public-data`
- **Question.** The NANOGrav 15-year background is somewhat flatter than the 13/3 spectral index of circular, gravitational-wave-driven black-hole binaries. Do the public free-spectrum and piecewise power-law reconstructions prefer a low-frequency turnover from environment or eccentricity, a new-physics spectrum, or neither, once population variance in the binary signal is included?
- **Why open.** No 20-year NANOGrav or IPTA DR3 background result was found as of December 2026, so the 15-year data remain the basis. Model comparisons so far give Bayes factors of order ten that move with the noise model.
- **Compute.** Fit the public spectral posteriors with binary populations including discreteness, turnover models, and cosmic-string, phase-transition and induced-wave templates. Repeat with each published pulsar-noise treatment.
- **Data/tools.** NANOGrav 15-year public posteriors and the 2026 piecewise reconstruction (arXiv:2601.09481), EPTA and PPTA releases (staged); sandbox or a modest node.
- **Good result.** Bayes factors for each model against the binary population, with the range across noise models.
- **Risk.** NANOGrav's own new-physics paper and many follow-ups cover much of this. A new data release would supersede it.

### 34. Is there a cutoff in the black-hole mass spectrum  `HPC, public-data`
- **Question.** The GWTC-4 population analysis finds a continuum that steepens above 35 solar masses with overdensities near 10 and 35. Some papers report a cutoff at 40-50 solar masses, as pair-instability would give, while flexible models find no sharp drop. Is the cutoff required by the data, and does it apply only to a low-spin subpopulation?
- **Why open.** The 2026 analyses disagree, and the answer depends on how mass, spin and redshift are modelled together.
- **Compute.** Run hierarchical inference on public posterior samples and sensitivity injections with parametric cutoff models, non-parametric mass models, and mixtures that tie the spin distribution to mass. Test recovery on mock catalogues.
- **Data/tools.** GWTC-4.0 posterior samples and injection sets from GWOSC and Zenodo; GPU hierarchical inference at ALCF.
- **Good result.** The Bayes factor for a cutoff against none under each model family, and the posterior on the cutoff mass.
- **Risk.** This is an active area with many papers in 2026. A new catalogue may appear (none found in searches).

### 35. Mass-model systematics in spectral-siren H0  `public-data, HPC`
- **Question.** Spectral sirens infer H0 from features in the source-frame mass spectrum. How much does H0 from GWTC-4 change between mass models that fit the data equally well, including one with an extra feature near 64 solar masses as a 2026 paper reports, and one in which the 35 solar-mass feature moves with redshift?
- **Why open.** The method's systematic floor is not established. If mass features evolve, the bias in H0 could exceed the statistical error expected from the next observing runs.
- **Compute.** Run joint population and cosmology inference under a set of mass models with and without redshift evolution. Record H0 and the model evidence for each. Simulate the same for a catalogue ten times larger.
- **Data/tools.** GWTC-4.0 posterior samples and injections; public codes icarogw or gwcosmo; a modest node for the catalogue, HPC for the forecast.
- **Good result.** The spread of H0 across acceptable models against the statistical error, now and for the larger catalogue.
- **Risk.** The LVK cosmology paper includes some model variation. Present errors are wide, so the forecast may be the main product.

### 36. Ringdown overtones in public strain data  `public-data`
- **Question.** Claims that the first overtone of the dominant quasinormal mode is detected in GW150914 have been disputed on grounds of start time, sampling rate and noise estimation. For the loudest public events, does one fixed and pre-registered analysis find overtones or higher modes consistent with the Kerr spectrum, and at what significance?
- **Why open.** Published significances for the same event range from below 2 to above 3.5 sigma. Louder events from the fourth observing run exist; whether their strain is public is to be checked.
- **Compute.** Run a time-domain ringdown analysis with a stated prescription for start time and noise covariance. Scan the start time. Calibrate the false-alarm rate with injections into off-source data.
- **Data/tools.** GWOSC strain data; public codes ringdown or pyRing; a modest node.
- **Good result.** The overtone amplitude posterior and its false-alarm probability per event, with the dependence on start time.
- **Risk.** The LVK has published ringdown tests on its loudest event. Results will depend on the prescription, and that dependence should itself be reported.

## H. Astroparticle

### 37. KM3-230213A against IceCube and Auger  `public-data`
- **Question.** KM3NeT's event of about 220 PeV is in 2.5-3 sigma tension with IceCube and Auger non-observations if it belongs to a steady isotropic flux. Under which hypothesis (steady diffuse, a transient, a single source in the direction's better KM3NeT exposure, cosmogenic with a given cosmic-ray composition) does the joint probability of all three observations become acceptable?
- **Why open.** Blazar, Galactic, cosmogenic and dark-matter origins have each been proposed in 2026 and none has been confirmed.
- **Compute.** Build a joint Poisson likelihood from public effective areas and live times for each spectral and temporal hypothesis. Include the event's energy uncertainty and sky position. Compute goodness-of-fit and the flux each hypothesis needs.
- **Data/tools.** KM3NeT event data release, IceCube extremely-high-energy effective areas, Auger exposure (staged); sandbox.
- **Good result.** A p-value for each hypothesis, and for transients the allowed duration and rate.
- **Risk.** KM3NeT and other groups have published joint fits. Public effective areas are coarse at these energies.

### 38. The air-shower muon deficit  `HPC, public-data`
- **Question.** Hadronic interaction models predict fewer muons than are measured in ultra-high-energy air showers. The retuned EPOS LHC-R is presented as raising both the shower-maximum depth and the muon number; in Auger tests it performs best but still needs a rescaling of the hadronic component (preliminary). Does any current model describe shower maximum, muon number and their fluctuations with one composition?
- **Why open.** The 2026 material is conference-level and titled as a question. The residual differs between models.
- **Compute.** Simulate proton to iron showers with each available model on HPC. Reweight to composition fractions fitted to shower-maximum data. Compare the predicted muon content and its fluctuations with Auger public and published data.
- **Data/tools.** CORSIKA with the public hadronic models, Auger Open Data and published muon measurements; ALCF for the shower library.
- **Good result.** The muon rescaling factor each model needs, with error, at 10^19 eV.
- **Risk.** Auger's open data are a fraction of the full set. Whether EPOS LHC-R is publicly distributed in CORSIKA is to be checked.

### 39. IceCube tracks against galaxy catalogues  `public-data, MCP`
- **Question.** The sources of most of the diffuse astrophysical neutrino flux are unidentified. Does the public IceCube ten-year track sample correlate with galaxy samples selected by star-formation rate or stellar mass, and what fraction of the diffuse flux can such galaxies supply?
- **Why open.** Individual associations (one active galaxy, the Galactic plane) account for a small part of the flux. Limits from cross-correlation depend on the catalogue and the weighting.
- **Compute.** Build weighted galaxy density maps from catalogues with star-formation rates. Run a stacked unbinned likelihood with the public instrument response. Calibrate with scrambled right ascension.
- **Data/tools.** IceCube public ten-year point-source data (staged); `galaxy.query_gswlc_catalog`, `galaxy.crossmatch_sdss_gswlc`, `galaxy.fetch_sdss_galaxies` for star-formation rates and masses; sandbox.
- **Good result.** A 90% upper limit, or a measurement, of the fraction of the diffuse flux from each weighting.
- **Risk.** IceCube and others have published catalogue stacking. The SDSS footprint is limited to the northern sky, which is where the track sample is most sensitive.

## I. Large-scale structure, simulations, emulators

### 40. Gas observables against matter-power suppression  `MCP`
- **Question.** Stacked kinetic SZ profiles and X-ray gas fractions favour strong feedback, with a 10 +/- 2% suppression of the matter power spectrum at k = 1 h/Mpc in one joint analysis (arXiv:2512.02954); another X-ray relation gives 5 +/- 4%, and some lensing analyses prefer weak feedback. In the HACC hydro emulator, which subgrid parameters reproduce the observed gas fractions and cluster pressure profiles, and what suppression do they imply?
- **Why open.** The mapping from gas observables to power suppression has been calibrated on other simulation suites with different subgrid physics. A check with an independent code is missing.
- **Compute.** Scan the five subgrid parameters. Fit emulated gas fractions and pressure profiles to published data. Propagate the posterior to the power-spectrum ratio. Compare with the two published values and with the baryon-boost model used in lensing.
- **Data/tools.** `hydro.list_observables`, `hydro.describe_parameters`, `hydro.predict_observable` (fGas, CPP, CGD, Pk-ratio, GSMF); `desc.ccl_baryon_boost`; published gas-fraction data (staged).
- **Good result.** The power suppression at k = 1 h/Mpc with error from this emulator.
- **Risk.** The design covers 110 simulations in 400 Mpc/h boxes, so the emulator error may exceed the differences of interest. It has no kinetic SZ observable.

### 41. Cluster counts across SZ, X-ray and optical catalogues  `MCP`
- **Question.** eROSITA's first-survey cluster cosmology gives a high S8 consistent with the CMB, the Planck SZ counts historically gave a low value, and SPT and ACT lie between. At a common cosmology and mass definition, are the catalogues' abundances mutually consistent, and what relative mass bias reconciles them?
- **Why open.** Each analysis uses its own mass calibration and selection model. A catalogue-level comparison on matched clusters with identical assumptions is not standard.
- **Compute.** Cross-match catalogues and measure mass ratios against redshift and mass. Predict counts at a Planck cosmology for each selection function. Profile sigma8 per catalogue. Refit weak-lensing masses where profiles are served.
- **Data/tools.** `clusters.fetch_cluster_catalog` (erass1, psz2, act_dr6, spt_sz, spt_ecs, des_y6_wazp), `clusters.crossmatch_catalogs`, `clusters.compare_mass_calibration`, `clusters.fetch_cluster_selection_function`, `clusters.predict_cluster_counts_lcdm`, `clusters.fit_cluster_wl_mass`.
- **Good result.** sigma8 per catalogue under one mass scale, and the mass-bias factor per catalogue that brings them together, with errors.
- **Risk.** Simplified selection functions can produce false disagreements. The count prediction uses a mass threshold, not a full observable-mass relation.

### 42. Small-scale linear power from the Lyman-alpha forest  `MCP`
- **Question.** The DESI DR1 one-dimensional flux power spectrum compresses to an amplitude 0.379 +/- 0.032 and slope -2.309 +/- 0.019 of the linear power at the pivot scale (arXiv:2601.21432). The earlier eBOSS data preferred a slope steeper than the CMB extrapolation. Is the DESI value consistent with eBOSS and with Planck LCDM, and what neutrino mass, running or dark-energy value would each need?
- **Why open.** Disagreement on the small-scale slope between Lyman-alpha and the CMB has been reported at 2-5 sigma depending on the analysis. Whether DESI removes it was not established in searches.
- **Compute.** Compute linear power at the pivot for LCDM, massive neutrinos and constant w. Derive amplitude and slope. Compare with both data sets. Translate offsets into a neutrino mass or a running.
- **Data/tools.** `spectra.compute_power_spectrum`, `spectra.get_eboss_data`, `spectra.list_cosmology_models`; `desc.ccl_matter_pk` as a cross-check; published DESI values.
- **Good result.** The tension in the amplitude-slope plane for each data set against Planck, and the running that would remove it.
- **Risk.** The server has no running parameter, so that step is done in the sandbox or with CCL. The DESI paper may state the result directly.

### 43. Inference that survives a change of subgrid model  `HPC`
- **Question.** Neural estimators trained on one galaxy-formation model in CAMELS often fail when tested on another. Which summary statistics or field-level representations give unbiased Omega_m and sigma8 across IllustrisTNG, SIMBA, Astrid and the other suites, and how much information is lost in exchange?
- **Why open.** Robustness to subgrid physics is the main obstacle to applying simulation-based inference to survey data. Reported successes are limited to particular fields and scales.
- **Compute.** Train estimators on each suite for several inputs (total-matter maps, gas maps, halo catalogues, scale-cut power spectra). Test on the others. Measure bias and error. Try domain-adaptation losses and training on mixed suites.
- **Data/tools.** CAMELS public maps and catalogues staged at ALCF; GPU training.
- **Good result.** A table of cross-suite bias in units of the reported error for each input, and the scale cut at which bias falls below one sigma.
- **Risk.** CAMELS boxes are 25 Mpc/h, so conclusions may not carry to survey scales. Many groups work on this, so each configuration must be checked against the literature.

### 44. The quasar number-count dipole  `public-data`
- **Question.** The CatWISE2020 quasar dipole is about twice the kinematic expectation from the CMB. Published significances range from 4.9 sigma down to 3.4-3.6 sigma in a 2025 reassessment (arXiv:2511.00822), and a 2026 analysis finds the direction misaligned by about 3 sigma. Do CatWISE and the Gaia-based Quaia catalogue give consistent dipoles under one mask, one estimator and one treatment of the selection function?
- **Why open.** The significance depends on the ecliptic-latitude correction, the mask and the clustering dipole. Quaia analyses have been reported as consistent with the kinematic value (to be checked).
- **Compute.** Apply a common mask and a Poisson likelihood estimator to both catalogues. Vary the ecliptic and dust templates. Measure spectral index and magnification bias from the catalogues. Calibrate with mocks that include clustering.
- **Data/tools.** CatWISE2020 quasar sample and Quaia (staged); healpy in the sandbox; `desc.namaster_mask_properties` if useful.
- **Good result.** The dipole amplitude and direction for each catalogue with errors, and the significance of the excess under each template choice.
- **Risk.** Much studied. The contribution is the like-for-like comparison of two catalogues.

### 45. Halo mass function universality in w0wa cosmologies  `HPC`
- **Question.** Cluster cosmology in evolving-dark-energy models relies on halo mass function fits calibrated mostly on LCDM and constant-w simulations. For the w0wa region preferred by DESI, how large is the departure from universality at cluster masses, and does it bias sigma8 or w from cluster counts at the precision of current catalogues?
- **Why open.** Emulators cover limited w0wa ranges, and a percent-level mass function at 10^14-10^15 solar masses has not been demonstrated for thawing models with phantom crossing.
- **Compute.** Run or post-process gravity-only simulations at several w0wa points with matched initial phases. Measure the mass function with two halo finders. Compare with universal fits and public emulators. Propagate the residual into a cluster-count forecast.
- **Data/tools.** HACC or another public N-body code at ALCF; `desc.ccl_halo_mass_function` as the universal-fit reference; `clusters.predict_cluster_counts_lcdm` for the survey context.
- **Good result.** The fractional mass-function residual against mass and redshift with errors, and the induced shift in sigma8 for an SPT-like sample.
- **Risk.** Existing emulators may already cover the region adequately (to be checked). Simulation cost is high for small statistical errors at the massive end.

## J. Statistical and ML methodology on real data

### 46. Prior dependence of the evidence for w0wa  `HPC, public-data`
- **Question.** Frequentist analyses give about 3 sigma for w0wa over LCDM with DESI DR2 + CMB + DES-Dovekie, while a 2026 Bayesian analysis (arXiv:2603.05472) finds that the evidence does not favour it. How does the Bayes factor depend on the prior ranges, on physically motivated priors and on the CMB likelihood, and at what prior volume do the two statements agree?
- **Why open.** The disagreement is about method, not data, and both camps cite the same chains. The dependence has not been mapped systematically.
- **Compute.** Run nested sampling for LCDM and w0wa over a grid of prior boxes and for quintessence-motivated priors, with each SN compilation. Compute profile likelihoods on the same likelihoods. Calibrate the frequentist significance with simulated data.
- **Data/tools.** Public likelihoods with Cobaya and PolyChord at ALCF; `sn` and `galaxy` servers for data consistency checks.
- **Good result.** A curve of ln Bayes factor against prior volume, and the calibrated p-value from simulations.
- **Risk.** Parts of this appear in the cited paper and in DESI's own work. Nested sampling with full CMB likelihoods is costly.

### 47. Do tension metrics agree on real chains  `MCP`
- **Question.** DES Y6 against the CMB is quoted as 1.8 sigma in full parameter space and 2.6 sigma along S8. For pairs of public chains (DES Y6, KiDS-Legacy, HSC Y3 against Planck and ACT DR6), do the parameter-difference, suspiciousness, goodness-of-fit-loss and eigenmode metrics give consistent answers, and which assumptions explain the cases where they differ?
- **Why open.** Collaborations choose different metrics, so quoted tensions cannot be compared. Non-Gaussian posteriors and priors on poorly constrained directions affect each metric differently.
- **Compute.** Load chains. Compute each metric using normalising-flow or kernel density estimates of the parameter-difference posterior. Repeat after removing prior-dominated directions. Validate on Gaussian mocks with known tension.
- **Data/tools.** `wl.fetch_wl_chain`, `wl.fetch_des_y6_chain`, `wl.analyze_wl_chain`, `cmb.fetch_cmb_chain`, `cmb.analyze_chain`; sandbox; `gaussian_tension` as the one-dimensional reference.
- **Good result.** A matrix of survey pairs against metrics in sigma, with every disagreement above 0.5 sigma explained.
- **Risk.** Some metrics need evidences or best-fit likelihoods that the chains may not contain. The sandbox lacks flow libraries unless staged.

### 48. Weakly supervised anomaly search on CMS Open Data  `HPC`
- **Question.** Weakly supervised resonance searches have been shown mostly on simulated benchmarks. On public CMS dijet or multijet data, does such a search with a data-driven background reach better sensitivity to injected signals than a bump hunt, and does it remain statistically valid with real detector effects and real correlations between features and mass?
- **Why open.** Collaboration results exist, but independent validation on real data is rare, and the calibration of p-values when features correlate with mass is unsettled.
- **Compute.** Select wide-jet pairs from open data. Compute substructure features. Run classification without labels in sliding mass windows, with a learned background template. Inject simulated signals at several cross-sections. Measure the false-positive rate on signal-free regions.
- **Data/tools.** CERN Open Data CMS jet data sets and simulation (years and formats to be checked); GPU training at ALCF.
- **Good result.** The cross-section at which each method reaches 3 sigma for two benchmark signals, and the measured false-positive rate with no signal.
- **Risk.** Trigger thresholds in the open data restrict the mass range. A null in the unblinded data is expected and must not be oversold.

## K. Numerical theory

### 49. Axion emission spectrum from string networks  `HPC`
- **Question.** For post-inflationary axions, the dark-matter mass prediction depends on the spectral index q of axion radiation from strings and on how the string density grows with the logarithm of the scale ratio. Recent adaptive-mesh simulations give q close to 1 and masses of 40-180 micro-eV, with a possible upward shift to about 300 from the collapse of the string-wall network. Does q drift with the logarithm, and does it stay above 1?
- **Why open.** Simulations reach a logarithm of about 9-10 and the physical value is about 70. A drift in q changes the extrapolated abundance several-fold, and groups disagree on whether one is seen.
- **Compute.** Run adaptive-mesh simulations of the complex scalar with several initial conditions and core-resolution settings. Measure the string density and the instantaneous emission spectrum with consistent masking of string cores. Fit q against the logarithm with a systematic error budget.
- **Data/tools.** A public AMR framework (AMReX-based or GRChombo-type) on ALCF.
- **Good result.** q with statistical and systematic errors in at least three logarithm bins, and the slope of q.
- **Risk.** Matching the largest published runs needs a leadership-class allocation. A smaller run may not add to existing results.

### 50. Gravitational waves from slow first-order transitions  `HPC`
- **Question.** Templates for gravitational waves from cosmological first-order phase transitions rest on the sound-shell model and on simulations of weak transitions. For strong or slow transitions, simulations show a deficit of kinetic energy and an early onset of non-linear flow. How do the amplitude and peak shape of the spectrum depend on strength and wall speed in that regime, and how wrong are the templates now used to interpret PTA data and forecast LISA?
- **Why open.** Simulations by different methods (coupled field-fluid, the Higgsless scheme, hybrid) cover different ranges and do not fully agree on the suppression or the spectral slopes.
- **Compute.** Run three-dimensional relativistic hydrodynamic simulations with nucleated bubbles for a grid of strengths and wall speeds. Measure the kinetic-energy fraction, the flow lifetime and the gravitational-wave spectrum. Fit corrections to the sound-shell template.
- **Data/tools.** A public relativistic hydrodynamics or lattice code on ALCF; published simulation results for cross-checks.
- **Good result.** The suppression factor of the spectrum against strength and wall speed with errors, and a corrected template with a stated range of validity.
- **Risk.** Resolving thin shells for strong deflagrations is costly. Several groups published new simulations in 2024-26 and may already cover the same grid (to be checked).
