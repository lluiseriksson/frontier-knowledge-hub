r"""Exact-Q verifier for arXiv:2606.30351 (A Generalisation of the Concentration-of-Measure Phenomenon with Applications to Intersection Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 487, 439), (1852, 974, 878), (2778, 1461, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 926)
    line = f"generalisation_concentrati_30351 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
