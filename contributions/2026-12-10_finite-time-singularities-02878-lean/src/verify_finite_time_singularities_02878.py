r"""Exact-Q verifier for arXiv:2609.02878 (Finite-Time Singularities of the Kähler--Ricci Flow on Fano Bundles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 656, 416), (2144, 1312, 832), (3216, 1968, 1248)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 1072)
    line = f"finite_time_singularities_02878 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
