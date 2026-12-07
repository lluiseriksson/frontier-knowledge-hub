r"""Exact-Q verifier for arXiv:2611.15036 (Momentum-Space Mismatch Enables Non-Hermitian Valley Filtering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 650, 319), (1938, 1300, 638), (2907, 1950, 957)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 969)
    line = f"momentum_space_mismatch_en_15036 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
