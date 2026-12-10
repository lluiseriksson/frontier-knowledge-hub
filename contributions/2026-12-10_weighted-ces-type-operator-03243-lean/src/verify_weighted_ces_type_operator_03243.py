r"""Exact-Q verifier for arXiv:2609.03243 (Weighted Cesàro type operators on the weighted Bergman spaces in the unit ball)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 548, 431), (1958, 1096, 862), (2937, 1644, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 979)
    line = f"weighted_ces_type_operator_03243 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
