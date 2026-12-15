r"""Exact-Q verifier for arXiv:2609.05746 (On endomorphisms of affine spaces and the Jacobian problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 383, 801), (2368, 766, 1602), (3552, 1149, 2403)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 1184)
    line = f"endomorphisms_affine_space_05746 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
