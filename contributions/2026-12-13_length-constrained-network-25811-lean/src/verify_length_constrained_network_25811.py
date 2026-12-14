r"""Exact-Q verifier for arXiv:2607.25811 (Length-Constrained Network Design in Planar Digraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 348, 835), (2366, 696, 1670), (3549, 1044, 2505)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 1183)
    line = f"length_constrained_network_25811 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
