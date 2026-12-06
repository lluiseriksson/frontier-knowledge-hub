{
  "cycle": 1066,
  "date": "2026-12-06",
  "slug": "leon_munoz_legendre_2isogeny_cycles",
  "arxiv_id": "2611.36130",
  "domain": "Arithmetic Geometry, Elliptic Curves & Isogeny Cryptography",
  "short_title": "Supersingular Legendre Recurrence and Product-Trace Identity for 2-Isogeny Cycles",
  "paper_title": "A recurrence characterization of supersingular Legendre curves and a product-trace identity for 2-isogeny cycles",
  "cert_sha": "PENDING",
  "lean_name": "LeonMunozLegendre2IsogenyCycles.lean",
  "verif_line": "PENDING",
  "table_summary": "Characterizes supersingular Legendre curves E_v: y^2 = x(x-1)(x-v^4) in char p >= 5 as those admissible v_0 in F_{p^2} for which every branch of v_{n+1}^2 = (v_n + v_n^{-1})/2 remains in F_{p^2}, links branches to finite-field AGM sequences, derives modular edge relations XY=g^3, X+Y=g^2-495g+54000, and proves for closed cycles of length N >= 2 that the endomorphism trace t obeys t == 1 (mod 4), |t| <= 2^{1+N/2}, and 2^N omega^2 - t omega + 1 = 0 in char p",
  "table_details": "Verified finite-field cycles over F_{p^2} (p=5,7,11,13,17), rational AGM invariance b_{n+1}^2 = a_n b_n, Legendre j-invariant transformations, Phi_2(X,Y)=0 parametrization via edge label g, and exact Frobenius trace quadratic 2^N omega^2 - t omega + 1 == 0 (mod p)",
  "opp_summary": "Test supersingularity and constrain cycle endomorphism traces in 2-isogeny graphs via the F_{p^2}-branching quadratic AGM recurrence and explicit edge-parameter relations.",
  "lemma_name": "leon_munoz_legendre_2isogeny_cycles",
  "lemma_statement": "Over F_{p^2} (p >= 5), all branches of v_{n+1}^2 = (v_n + v_n^{-1})/2 stay in F_{p^2} iff E_{v_0} is supersingular; for any length-N cycle (N >= 2) with product omega = prod v_n, the composite 2^N-isogeny has trace t == 1 (mod 4), |t| <= 2^{1+N/2}, and 2^N omega^2 - t omega + 1 = 0 in F_{p^2}.",
  "findings": [
    "- All-Branch F_{p^2} Supersingularity Criterion (Thm. A): relates sign choices in v_{n+1}^2 = (v_n+v_n^{-1})/2 to finite-field AGM graphs where ordinary components cannot trap all branches.",
    "- Cycle Product-Trace Quadratic Identity (Thm. B): transports an order-4 point around the N-cycle to pin t == 1 (mod 4) and 2^N omega^2 - t omega + 1 = 0 from the differential pullback 2^N omega."
  ]
}
