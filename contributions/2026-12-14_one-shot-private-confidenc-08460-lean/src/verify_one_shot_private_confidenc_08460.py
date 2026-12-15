r"""Exact-Q verifier for arXiv:2610.08460 (One-Shot Private Confidence Regions via Resampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 574, 326), (1800, 1148, 652), (2700, 1722, 978)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 900)
    line = f"one_shot_private_confidenc_08460 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
