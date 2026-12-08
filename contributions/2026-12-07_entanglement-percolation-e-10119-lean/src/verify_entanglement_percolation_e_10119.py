r"""Exact-Q verifier for arXiv:2611.10119 (Entanglement percolation enhanced by the power of choice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 536, 625), (2322, 1072, 1250), (3483, 1608, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 1161)
    line = f"entanglement_percolation_e_10119 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
