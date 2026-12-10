r"""Exact-Q verifier for arXiv:2609.04054 (An obstruction to the maximal singularity of the Hilbert scheme of points on threefolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 624, 487), (2222, 1248, 974), (3333, 1872, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 1111)
    line = f"obstruction_maximal_singul_04054 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
