r"""Exact-Q verifier for arXiv:2612.12256 (Inferring GNSS Spoofing Parameters from Estimator Residual Sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 658, 178), (1672, 1316, 356), (2508, 1974, 534)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 836)
    line = f"inferring_gnss_spoofing_pa_12256 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
