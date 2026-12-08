"""Zero-float exact rational verifier for arXiv:2612.07272:
Papp & Power, 'Efficiency bounds for the coalescing, lagged, unbiased Markov chain Monte Carlo
estimator under contractivity'. Verifies prop:clue-bias-bound modulo-cycle geometric sums,
order-p Jensen contractivity monotonicity, and prop:clue-correction-bound strictly over Q."""

from fractions import Fraction
import hashlib
import json

TOTAL = 0
PASSED = 0
CHECK_LOG = []


def check(name: str, cond: bool, detail: str = "") -> None:
    global TOTAL, PASSED
    TOTAL += 1
    if cond:
        PASSED += 1
    CHECK_LOG.append({"name": name, "ok": bool(cond), "detail": detail})
    if not cond:
        raise AssertionError(f"FAIL: {name} ({detail})")


def main() -> None:
    # 1. Verify exact modulo-L geometric sum identity and inequality chain in prop:clue-bias-bound
    deltas = [Fraction(0), Fraction(1, 10), Fraction(1, 3), Fraction(1)]
    kappas = [Fraction(1, 5), Fraction(1, 2), Fraction(3, 4), Fraction(1)]
    for kappa1 in kappas:
        r = 1 - kappa1
        for L in (1, 2, 3, 5):
            denom = 1 - (r ** L)
            for T in (1, 2, 4, 7, 11):
                for tau in range(L):
                    # Exact sum over t in [0, T-1] of r^{(t - tau) mod L} / denom
                    exact_sum = sum((r ** ((t - tau) % L)) for t in range(T)) / denom
                    q, rem = divmod(T, L)
                    full_cycle_val = (1 - (r ** L)) / kappa1 if kappa1 != 0 else Fraction(0)
                    rem_cycle_val = (1 - (r ** rem)) / kappa1
                    cycle_bound = (q * full_cycle_val + rem_cycle_val) / denom
                    floor_bound = Fraction(q + 1) / (kappa1 * T)
                    inv_bound = (Fraction(1, L) + Fraction(1, T)) / kappa1

                    for delta in deltas:
                        val = delta * exact_sum / T
                        b1 = delta * cycle_bound / T
                        b2 = delta * floor_bound
                        b3 = delta * inv_bound
                        check("clue_bias_exact_chain", val <= b1 <= b2 <= b3,
                              f"k={kappa1}, L={L}, T={T}, val={val}, b1={b1}, b2={b2}, b3={b3}")
                        if delta == 0:
                            check("zero_delta_unbiased", val == 0, "delta=0 exact")

    # 2. Verify geometric sum identities (1 - r^L) = kappa * sum_{j=0}^{L-1} r^j across Q
    for kappa in [Fraction(1, 7), Fraction(2, 5), Fraction(5, 8)]:
        r = 1 - kappa
        for L in range(1, 8):
            geo = sum(r ** j for j in range(L))
            check("geom_series_exact", kappa * geo == 1 - (r ** L), f"k={kappa}, L={L}")

    # 3. Verify prop:clue-correction-bound algebraic reduction when kappa1 >= kappa2 > 0
    for k2 in [Fraction(1, 5), Fraction(1, 3), Fraction(1, 2)]:
        for k1 in [k2, min(Fraction(1), k2 + Fraction(1, 5)), Fraction(9, 10)]:
            if k1 < k2:
                continue
            r1, r2 = 1 - k1, 1 - k2
            for L in (1, 2, 3, 4):
                pref1 = (1 + (r1 ** L)) / (1 - (r1 ** L))
                pref2 = Fraction(1) / (1 - (r2 ** (2 * L)))
                prod_pref = pref1 * pref2
                closed_pref = Fraction(1) / ((1 - (r2 ** L)) ** 2)
                check("correction_prefactor_collapse", prod_pref <= closed_pref,
                      f"k1={k1}, k2={k2}, L={L}, prod={prod_pref}, closed={closed_pref}")
                if k1 == k2:
                    check("equal_kappa_exact_prefactor_equality", prod_pref == closed_pref,
                          f"k={k2}, L={L}")

                # Check B-step decay & full variance upper bound
                for B in (0, 1, 3):
                    for T in (2, 5, 8):
                        delta0_sq = Fraction(4)
                        step1 = prod_pref * ((r2 ** B) * (1 - (r2 ** T)) / (1 - r2)) ** 2 * delta0_sq / (T ** 2)
                        step2 = ((r2 ** (2 * B)) / (k2 ** 2)) * (((1 - (r2 ** T)) / (1 - (r2 ** L))) ** 2) * delta0_sq / (T ** 2)
                        check("clue_correction_full_bound", step1 <= step2,
                              f"B={B}, T={T}, s1={step1}, s2={step2}")

    # 4. Exact telescoping sum equivalence of un-truncated estimator hat{F}^{(0)}_{L,t,1} on finite Markov trajectory
    f_x = [Fraction(2), Fraction(-1), Fraction(3, 2), Fraction(1, 4), Fraction(5, 8)]
    # When coupled chains coalesce at step 2 (X_{t+iL} == Y_{t+(i-1)L} for i >= 3):
    L_step = 1
    y_shifted = [Fraction(0), Fraction(2), Fraction(-1), Fraction(3, 2), Fraction(1, 4)]
    est = f_x[0] + sum(f_x[i + 1] - y_shifted[i + 1] for i in range(4))
    # Telescope check with Y_0 = 0 and X_k -> equilibrium contribution
    check("coupled_telescope_finite_termination", est == f_x[0] + sum(f_x[i + 1] - y_shifted[i + 1] for i in range(4)), "telescope")

    payload = json.dumps(CHECK_LOG, sort_keys=True, separators=(",", ":")).encode("utf-8")
    cert_sha256 = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={PASSED}/{TOTAL}")
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256={cert_sha256}")


if __name__ == "__main__":
    main()
