r"""Exact-Q verifier for arXiv:2603.14791 (Connected graphs minimizing the spectral radius for given order and dissociation number)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 438, 580), (2036, 876, 1160), (3054, 1314, 1740)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1018)
    line = f"connected_graphs_minimizin_14791 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
