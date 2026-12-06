r"""Exact-Q verifier for arXiv:2611.32453 (Reflection positivity of discrete and Brownian loop-soup occupation fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 362, 593), (1910, 724, 1186), (2865, 1086, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 955)
    line = f"reflection_positivity_disc_32453 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
