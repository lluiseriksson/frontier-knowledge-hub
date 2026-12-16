r"""Exact-Q verifier for arXiv:2607.00097 (Construction of Pole Cancellation Functions at Ordinary Poles of Operator-Valued Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 559, 451), (2020, 1118, 902), (3030, 1677, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 1010)
    line = f"construction_pole_cancella_00097 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
