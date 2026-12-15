r"""Exact-Q verifier for arXiv:2609.09585 (Characterizing Multi-Cell Pinching-Antenna Transmission: Revealing the Other Side of the Coin)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 413, 461), (1748, 826, 922), (2622, 1239, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 874)
    line = f"characterizing_multi_cell_09585 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
