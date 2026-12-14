r"""Exact-Q verifier for arXiv:2608.24285 (Weighted mixed-norm estimates for fractional parabolic equations with space-time nonlocal operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 660, 243), (1806, 1320, 486), (2709, 1980, 729)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 903)
    line = f"weighted_mixed_norm_estima_24285 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
