Recoverability reproducibility
Version 1.0 — 2026-11-28.
Environment and evidence
Recorded reproduction environment: Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, mpmath 1.3.0. rev01_reproduction.json records byte-identical reproduction of the original three result files. The current packaging step checks stored artifacts and recomputes all four quotient separations using rational endpoints; it does not rerun every numerical campaign. Independent interval-library validation remains open.
Reproduction sequence
Work in a copy of this directory to preserve archived results. Install numpy, scipy and mpmath. Use the supplied JSON inputs and execute:
python injectivity_interval_certificate.py
python collision_interval_certificate.py
python final_recovery_controls.py
python can05_certify.py
python can06_07_col04.py
The final command regenerates the fourth certificate and scan; the archived JSON additionally contains the quotient gap from a separate rational control. Run python verify_quotient.py to recompute all four gaps without modifying the archive. Floating-point searches and preconditioners can differ across environments; verify interval inclusion and positivity rather than requiring byte identity across platforms. The block probe is exploratory, not required for replay of the archived collision witnesses.
Artifact manifest
SHA-256 of packaged source and data files:
e70538656bc1ccb21af196acf06713baa358ff19488741823f8ef26950204d11 injectivity_certification.py
65f2b017105ab8f795de39aa3f47e22bfa26e19f1eae99450bbe38459ba0f374 injectivity_certification_results.json
adba59c3bd33fa3e2937d8b4e9eb91e16ffe3b695effcc33392185da391b4989 injectivity_interval_certificate.py
21540a1b05debc3ac0674ae571f42aee963ac9c3d1f3dcad223906f62b485ce7 injectivity_interval_results.json
793ce40c31bcd6362317964091f894e6ca6ecbe6bd27f1bb3bb412668e01ea48 injectivity_regimes_audit.py
cef5d10787701ebfd18915682cba27090d80e3440b44ea129d4bbf95a4d96a13 injectivity_regimes_results.json
03c12925103c6e6a2d2c9de4502d28999b787189792357abcbbea47a4e63501b collision_interval_certificate.py
e086cc2b042c80216cc0873b7aec68a41b4b6f304c40040f7dadf20485190fa3 collision_interval_results.json
90d67d2eb44e743599dfe85fa3d2919a0a0567568b68f0d1d79243b9af7f35bb final_recovery_controls.py
76f1ce7fdcae898989199cf9368c88a2e43a4ed0dbf034553d311ec3b5aec596 final_recovery_controls.json
dbf387a5d145fb560d4cfa23a7c8da89107f0981077e6dd868271f2a593a95e8 can05_block_probe.py
77b882075b6fc878f0940a253e73f6af9a39b22ee398884e5592ae576b145b29 can05_block_results.json
98f88ac45a9dc725b233510b60f00f169203c1458b1a19598c5f04292f2515e5 can05_certify.py
244c9cad1a87101d65a67d8a220300fc03b8b2029bfb4e54a423cedf14aed9aa can05_interval_results.json
3b1e29c581f8b5677ace7113a6ebf5d4e8785efd8a488dfc37b17db2cb064c0a can06_07_col04.py
903dab92a6a265f98681efb95f1451c2ac08caab3a57d5e4fabb381991333bc8 col04_certificate.py
0340d0afd01b6d43eccb1b87d7595f81e8d3af2bbc792b4379dd398960e54563 can06_07_col04.json
39955aaf220a00a64b069c615e86b52833dd34b7bcb3a0d340ed3ccb6eddb314 rev01_reproduction.json
Limitations and publication status
The triangular proof uses an independent trace argument rather than the previously expanded coefficient expression. The fourth collision's standalone quotient check is integrated as a separate read-only verifier. No external audit, upstream commit verification or physical equivalence is asserted. The phase is documentarily consolidated, not a complete classification of canonical parameters. No repository changes are performed by this package.
Governance
Nivel II retenido · Nivel III abierto · λ reservado al 4º Factor · v1.6 y v1.7 aisladas · Episodio 44 intacto. No se afirma equivalencia física con TRCG.
