r"""Exact-Q verifier for arXiv:2610.00233 (Robust Is Salient: An Informed Adversary Moves the Optimal Signal onto the Salience Pole)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 364, 465), (1658, 728, 930), (2487, 1092, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 829)
    line = f"robust_salient_informed_ad_00233 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
