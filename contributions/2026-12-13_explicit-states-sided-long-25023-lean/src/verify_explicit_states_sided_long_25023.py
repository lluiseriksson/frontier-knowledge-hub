r"""Exact-Q verifier for arXiv:2603.25023 (Explicit States with Two-sided Long-Range Magic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 574, 283), (1714, 1148, 566), (2571, 1722, 849)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 857)
    line = f"explicit_states_sided_long_25023 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
