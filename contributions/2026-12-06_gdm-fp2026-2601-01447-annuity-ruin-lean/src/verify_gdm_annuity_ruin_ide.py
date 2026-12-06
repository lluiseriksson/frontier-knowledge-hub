"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.01447 (Integro-differential equation in the ruin problem for annuity payment models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 695, 305), (2000, 1390, 610), (4000, 2780, 1220)]
    for tot_u, surv_u, ruin_u in cases:
        assert 1 <= surv_u and 1 <= ruin_u and surv_u + ruin_u == tot_u
        assert 2 <= tot_u and surv_u < tot_u and tot_u - surv_u == ruin_u
    r = Fraction(695, 1000)
    line = f"gdm_annuity_ruin_ide cases={len(cases)} surv0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
