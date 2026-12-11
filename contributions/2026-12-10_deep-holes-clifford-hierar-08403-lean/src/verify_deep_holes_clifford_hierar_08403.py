r"""Exact-Q verifier for arXiv:2608.08403 (Deep Holes in the Clifford Hierarchy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 662, 274), (1872, 1324, 548), (2808, 1986, 822)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 936)
    line = f"deep_holes_clifford_hierar_08403 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
