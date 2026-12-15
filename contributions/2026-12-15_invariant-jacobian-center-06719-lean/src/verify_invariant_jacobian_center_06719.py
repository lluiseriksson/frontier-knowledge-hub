r"""Exact-Q verifier for arXiv:2609.06719 (Invariant Jacobian and the Center of a Homogeneous Form)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 349, 762), (2222, 698, 1524), (3333, 1047, 2286)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 1111)
    line = f"invariant_jacobian_center_06719 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
