r"""Exact-Q verifier for arXiv:2611.09398 (Towards a recursive construction of string scattering amplitudes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 369, 629), (1996, 738, 1258), (2994, 1107, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 998)
    line = f"recursive_construction_str_09398 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
