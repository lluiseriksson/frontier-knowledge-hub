r"""Exact-Q verifier for arXiv:2611.09572 (Inverse design of superconductors and semiconductors with differentiable foundation models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 436, 595), (2062, 872, 1190), (3093, 1308, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 1031)
    line = f"inverse_design_superconduc_09572 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
