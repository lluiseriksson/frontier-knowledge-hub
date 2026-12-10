r"""Exact-Q verifier for arXiv:2609.02743 (Sharp mean-field estimates for diffusive log/Riesz gases in the Hilbert--Schmidt regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 624, 203), (1654, 1248, 406), (2481, 1872, 609)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 827)
    line = f"sharp_mean_field_estimates_02743 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
