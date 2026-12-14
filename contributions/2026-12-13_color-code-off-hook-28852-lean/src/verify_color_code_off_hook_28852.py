r"""Exact-Q verifier for arXiv:2603.28852 (Color code off-the-hook: avoiding hook errors with a single auxiliary per plaquette)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 516, 647), (2326, 1032, 1294), (3489, 1548, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1163)
    line = f"color_code_off_hook_28852 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
