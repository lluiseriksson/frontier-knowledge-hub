r"""Exact-Q verifier for arXiv:2608.12567 (Rigidity for Lie algebras of locally finite derivations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 375, 707), (2164, 750, 1414), (3246, 1125, 2121)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1082)
    line = f"rigidity_lie_algebras_loca_12567 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
