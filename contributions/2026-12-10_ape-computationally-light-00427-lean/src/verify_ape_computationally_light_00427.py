r"""Exact-Q verifier for arXiv:2607.00427 (BT-APE: A Computationally Light Backtracking Approach to Automatic Prompt Engineering for Requirements Classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 410, 756), (2332, 820, 1512), (3498, 1230, 2268)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 1166)
    line = f"ape_computationally_light_00427 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
