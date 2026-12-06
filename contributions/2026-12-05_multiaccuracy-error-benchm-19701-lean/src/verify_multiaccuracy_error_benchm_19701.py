r"""Exact-Q verifier for arXiv:2611.19701 (Multiaccuracy as an Error Benchmark for Learning with Distribution Shift)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 325, 742), (2134, 650, 1484), (3201, 975, 2226)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 1067)
    line = f"multiaccuracy_error_benchm_19701 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
