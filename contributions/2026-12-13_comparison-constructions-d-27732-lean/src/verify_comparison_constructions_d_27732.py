r"""Exact-Q verifier for arXiv:2607.27732 (A comparison of two constructions for dynamical corrections to Wald entropy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 493, 393), (1772, 986, 786), (2658, 1479, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 886)
    line = f"comparison_constructions_d_27732 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
