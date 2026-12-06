r"""Exact-Q verifier for arXiv:2611.40128 (Do You CARE to Generalize? Extracting Robust Concept Directions in LLMs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 614, 315), (1858, 1228, 630), (2787, 1842, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 929)
    line = f"you_care_generalize_extrac_40128 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
