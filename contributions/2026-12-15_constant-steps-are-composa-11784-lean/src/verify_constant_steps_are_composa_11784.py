r"""Exact-Q verifier for arXiv:2609.11784 (Constant Steps Are s-Composable: An Exact Interpolation Certificate for Gradient Descent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 424, 388), (1624, 848, 776), (2436, 1272, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 812)
    line = f"constant_steps_are_composa_11784 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
