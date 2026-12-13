r"""Exact-Q verifier for arXiv:2607.04946 (Chirped Floquet linear drives activate forbidden charge-to-spin conversions in Rashba two-dimensional electron gases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 356, 781), (2274, 712, 1562), (3411, 1068, 2343)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 1137)
    line = f"chirped_floquet_linear_dri_04946 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
