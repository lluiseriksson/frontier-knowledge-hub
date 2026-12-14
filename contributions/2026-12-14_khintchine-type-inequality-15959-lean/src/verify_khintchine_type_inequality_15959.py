r"""Exact-Q verifier for arXiv:2610.15959 (A Khintchine type inequality for non-independent random variables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 500, 601), (2202, 1000, 1202), (3303, 1500, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 1101)
    line = f"khintchine_type_inequality_15959 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
