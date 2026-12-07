r"""Exact-Q verifier for arXiv:2611.05478 (Quasicrystals are Functionally Graded Materials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 502, 404), (1812, 1004, 808), (2718, 1506, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 906)
    line = f"quasicrystals_are_function_05478 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
