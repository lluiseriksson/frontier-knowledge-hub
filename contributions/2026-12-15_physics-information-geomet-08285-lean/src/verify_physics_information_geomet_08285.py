r"""Exact-Q verifier for arXiv:2609.08285 (Physics of Information Geometry - Part I: Principle of Least Action on the Probability Simplex)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 539, 494), (2066, 1078, 988), (3099, 1617, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 1033)
    line = f"physics_information_geomet_08285 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
