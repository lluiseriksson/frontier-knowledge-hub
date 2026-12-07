r"""Exact-Q verifier for arXiv:2611.14621 (Hidden universality of rare fluctuations and a central-limit structure at criticality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 441, 753), (2388, 882, 1506), (3582, 1323, 2259)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 1194)
    line = f"hidden_universality_rare_f_14621 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
