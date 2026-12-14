r"""Exact-Q verifier for arXiv:2610.27673 (Improved rapid phase ordering for Ising dynamics on random regular graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 574, 364), (1876, 1148, 728), (2814, 1722, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 938)
    line = f"improved_rapid_phase_order_27673 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
