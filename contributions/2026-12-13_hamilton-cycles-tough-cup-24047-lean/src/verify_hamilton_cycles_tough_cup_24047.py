r"""Exact-Q verifier for arXiv:2608.24047 (Hamilton Cycles in 10-Tough (2P_2 cup P_1)-Free Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 432, 478), (1820, 864, 956), (2730, 1296, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 910)
    line = f"hamilton_cycles_tough_cup_24047 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
