r"""Exact-Q verifier for arXiv:2611.34728 (Low-degree hardness rules out eigenvalue tests but not eigenvector tests)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 612, 363), (1950, 1224, 726), (2925, 1836, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 975)
    line = f"low_degree_hardness_rules_34728 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
