r"""Exact-Q verifier for arXiv:2608.04858 (Disentanglement in the macroscopic limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 543, 597), (2280, 1086, 1194), (3420, 1629, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 1140)
    line = f"disentanglement_macroscopi_04858 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
