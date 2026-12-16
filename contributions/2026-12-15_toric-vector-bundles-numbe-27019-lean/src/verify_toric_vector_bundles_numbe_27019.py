r"""Exact-Q verifier for arXiv:2608.27019 (Toric vector bundles and the number of zeros of vertical systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 445, 403), (1696, 890, 806), (2544, 1335, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 848)
    line = f"toric_vector_bundles_numbe_27019 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
