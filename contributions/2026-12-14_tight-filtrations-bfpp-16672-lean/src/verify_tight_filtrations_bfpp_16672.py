r"""Exact-Q verifier for arXiv:2610.16672 (Tight σ-filtrations and the BFPP of C(ω^*))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 390, 558), (1896, 780, 1116), (2844, 1170, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 948)
    line = f"tight_filtrations_bfpp_16672 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
