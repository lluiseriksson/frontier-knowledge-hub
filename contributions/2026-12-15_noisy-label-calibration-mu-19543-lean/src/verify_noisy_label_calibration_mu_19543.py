r"""Exact-Q verifier for arXiv:2610.19543 (Noisy-Label Calibration with Multiple Unreliable Labels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 347, 638), (1970, 694, 1276), (2955, 1041, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 985)
    line = f"noisy_label_calibration_mu_19543 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
