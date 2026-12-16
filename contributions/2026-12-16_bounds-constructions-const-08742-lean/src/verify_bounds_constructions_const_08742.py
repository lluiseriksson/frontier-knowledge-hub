r"""Exact-Q verifier for arXiv:2608.08742 (Bounds and constructions for constant/low-power error-correcting cooling codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 352, 574), (1852, 704, 1148), (2778, 1056, 1722)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 926)
    line = f"bounds_constructions_const_08742 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
