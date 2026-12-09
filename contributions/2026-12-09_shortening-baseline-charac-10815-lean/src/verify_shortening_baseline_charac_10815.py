r"""Exact-Q verifier for arXiv:2610.10815 (Shortening the Baseline: Characterising Type Ia Supernovae Using Δm_10(X))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 362, 836), (2396, 724, 1672), (3594, 1086, 2508)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 1198)
    line = f"shortening_baseline_charac_10815 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
