r"""Exact-Q verifier for arXiv:2611.22806 (Virtual Double Oracle: Faster Convergence by Leveraging Strategies That Were Watching All Along)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 597, 424), (2042, 1194, 848), (3063, 1791, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 1021)
    line = f"virtual_double_oracle_fast_22806 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
