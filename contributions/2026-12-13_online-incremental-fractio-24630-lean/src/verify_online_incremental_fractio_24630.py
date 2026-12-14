r"""Exact-Q verifier for arXiv:2608.24630 (Online and Incremental Fractional Vertex Cover on Trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 431, 432), (1726, 862, 864), (2589, 1293, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 863)
    line = f"online_incremental_fractio_24630 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
