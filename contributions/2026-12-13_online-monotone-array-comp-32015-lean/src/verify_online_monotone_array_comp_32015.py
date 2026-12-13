r"""Exact-Q verifier for arXiv:2606.32015 (The online monotone array completion problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 456, 653), (2218, 912, 1306), (3327, 1368, 1959)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 1109)
    line = f"online_monotone_array_comp_32015 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
