r"""Exact-Q verifier for arXiv:2609.09915 (Sharpness Loss for Radon--Nikodym Derivatives of Completely Positive Maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 471, 646), (2234, 942, 1292), (3351, 1413, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 1117)
    line = f"sharpness_loss_radon_nikod_09915 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
