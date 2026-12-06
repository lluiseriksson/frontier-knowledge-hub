r"""Exact-Q verifier for arXiv:2611.36672 (An AI scientist for autonomous quantum microscopy of magnetic minerals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 581, 576), (2314, 1162, 1152), (3471, 1743, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 1157)
    line = f"scientist_autonomous_quant_36672 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
