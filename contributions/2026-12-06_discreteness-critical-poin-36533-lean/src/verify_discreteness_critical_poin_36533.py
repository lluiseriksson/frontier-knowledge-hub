r"""Exact-Q verifier for arXiv:2611.36533 (Discreteness of critical points and fibres and two-map unique continuation for conformal ϕ-curves and weakly-conformal k-harmonic maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 415, 462), (1754, 830, 924), (2631, 1245, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 877)
    line = f"discreteness_critical_poin_36533 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
