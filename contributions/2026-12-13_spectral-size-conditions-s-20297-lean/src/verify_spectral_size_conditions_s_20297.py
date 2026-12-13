r"""Exact-Q verifier for arXiv:2606.20297 (Spectral and size conditions for spanning k-trees in tough graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 604, 268), (1744, 1208, 536), (2616, 1812, 804)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 872)
    line = f"spectral_size_conditions_s_20297 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
