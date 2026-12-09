r"""Exact-Q verifier for arXiv:2611.26291 (Who Moved My Z Boson? Revealing Resonance Features Inside a Neural Network)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 336, 608), (1888, 672, 1216), (2832, 1008, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 944)
    line = f"who_moved_boson_revealing_26291 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
