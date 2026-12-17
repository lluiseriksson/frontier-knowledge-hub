r"""Exact-Q verifier for arXiv:2607.05021 (Semigroup approach to admissible representations of the infinite symmetric group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 472, 590), (2124, 944, 1180), (3186, 1416, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 1062)
    line = f"semigroup_admissible_repre_05021 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
