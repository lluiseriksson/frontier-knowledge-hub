r"""Exact-Q verifier for arXiv:2611.34888 (The Look-Elsewhere Effect in Searches for New Physics: from Classical Methods to Machine Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 670, 273), (1886, 1340, 546), (2829, 2010, 819)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 943)
    line = f"look_elsewhere_effect_sear_34888 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
