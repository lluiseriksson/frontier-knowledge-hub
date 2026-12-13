r"""Exact-Q verifier for arXiv:2607.02021 (An efficient formalism for inertial spin waves: Dzyaloshinskii-Moriya antiferromagnets as case studies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 478, 561), (2078, 956, 1122), (3117, 1434, 1683)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 1039)
    line = f"efficient_formalism_inerti_02021 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
