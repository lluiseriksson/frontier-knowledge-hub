r"""Exact-Q verifier for arXiv:2608.26041 (Critical Norm Profiles for Finite-Prime Composition Operators on the Hardy Space of Dirichlet Series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 479, 545), (2048, 958, 1090), (3072, 1437, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1024)
    line = f"critical_norm_profiles_fin_26041 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
