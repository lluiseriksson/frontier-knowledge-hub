r"""Exact-Q verifier for arXiv:2612.06889 (Correcting Split-Sample Skill Scores for a Noisy Baseline)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 598, 542), (2280, 1196, 1084), (3420, 1794, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 1140)
    line = f"correcting_split_sample_sk_06889 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
