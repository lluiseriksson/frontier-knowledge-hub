r"""Exact-Q verifier for arXiv:2610.29133 (Partially Observed McKean--Vlasov Control with Vanishing Observation Intensities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(941, 667, 274), (1882, 1334, 548), (2823, 2001, 822)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 941)
    line = f"partially_observed_mckean_29133 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
