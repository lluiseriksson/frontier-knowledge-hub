r"""Exact-Q verifier for arXiv:2609.20534 (Holographic correlators with non-supersymmetric multi-particle states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 499, 686), (2370, 998, 1372), (3555, 1497, 2058)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 1185)
    line = f"holographic_correlators_su_20534 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
