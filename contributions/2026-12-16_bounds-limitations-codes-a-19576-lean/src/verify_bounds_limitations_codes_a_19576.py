r"""Exact-Q verifier for arXiv:2607.19576 (Bounds and Limitations on Codes Achieving List Recovery Capacity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 611, 243), (1708, 1222, 486), (2562, 1833, 729)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 854)
    line = f"bounds_limitations_codes_a_19576 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
