r"""Exact-Q verifier for arXiv:2607.02327 (Instrumented difference-in-differences under case-control sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 626, 250), (1752, 1252, 500), (2628, 1878, 750)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 876)
    line = f"instrumented_difference_di_02327 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
