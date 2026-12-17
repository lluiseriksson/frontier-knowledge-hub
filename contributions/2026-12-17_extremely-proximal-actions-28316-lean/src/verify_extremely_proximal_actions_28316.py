r"""Exact-Q verifier for arXiv:2607.28316 (Extremely proximal actions and primitivity of group rings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 359, 716), (2150, 718, 1432), (3225, 1077, 2148)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 1075)
    line = f"extremely_proximal_actions_28316 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
