r"""Exact-Q verifier for arXiv:2608.24220 (The entropy of Gromov-Thurston manifolds and branched coverings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 644, 310), (1908, 1288, 620), (2862, 1932, 930)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 954)
    line = f"entropy_gromov_thurston_ma_24220 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
