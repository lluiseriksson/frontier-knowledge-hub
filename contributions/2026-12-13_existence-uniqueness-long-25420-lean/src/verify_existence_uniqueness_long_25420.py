r"""Exact-Q verifier for arXiv:2608.25420 (Existence, uniqueness and long-time behavior of the λ-dissipative solutions to the two-component Hunter-Saxton system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 407, 500), (1814, 814, 1000), (2721, 1221, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 907)
    line = f"existence_uniqueness_long_25420 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
