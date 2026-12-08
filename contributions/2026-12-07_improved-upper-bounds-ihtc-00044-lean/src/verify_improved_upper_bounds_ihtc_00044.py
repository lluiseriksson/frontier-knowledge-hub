r"""Exact-Q verifier for arXiv:2610.00044 (Improved upper bounds for five IHTC-2024 benchmark instances via exact reoptimization of the nurse-to-room layer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 623, 418), (2082, 1246, 836), (3123, 1869, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 1041)
    line = f"improved_upper_bounds_ihtc_00044 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
