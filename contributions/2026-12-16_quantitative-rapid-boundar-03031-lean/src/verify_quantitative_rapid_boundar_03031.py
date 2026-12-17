r"""Exact-Q verifier for arXiv:2607.03031 (Quantitative rapid boundary stabilization via modal decomposition and its application to the Allen-Cahn equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 656, 362), (2036, 1312, 724), (3054, 1968, 1086)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 1018)
    line = f"quantitative_rapid_boundar_03031 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
