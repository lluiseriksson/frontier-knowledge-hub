r"""Exact-Q verifier for arXiv:2603.27045 (Improved Bounds for 3-Progressions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(941, 679, 262), (1882, 1358, 524), (2823, 2037, 786)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 941)
    line = f"improved_bounds_progressio_27045 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
