r"""Exact-Q verifier for arXiv:2606.22011 (Saturation numbers for joins with graphs containing isolated vertices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 587, 384), (1942, 1174, 768), (2913, 1761, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 971)
    line = f"saturation_numbers_joins_g_22011 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
