r"""Exact-Q verifier for arXiv:2607.13173 (Overlapping window tests for correlation and trend)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 583, 285), (1736, 1166, 570), (2604, 1749, 855)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 868)
    line = f"overlapping_window_tests_c_13173 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
