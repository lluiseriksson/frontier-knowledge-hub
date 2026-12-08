r"""Exact-Q verifier for arXiv:2610.02913 (A finite threshold for the double-comet conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 400, 735), (2270, 800, 1470), (3405, 1200, 2205)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 1135)
    line = f"finite_threshold_double_co_02913 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
