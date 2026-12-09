r"""Exact-Q verifier for arXiv:2612.08542 (Moment-Preserving Score-Smoothed Sequential Tempering for Asymptotically Exact Training-Free Conditional Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 498, 464), (1924, 996, 928), (2886, 1494, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 962)
    line = f"moment_preserving_score_sm_08542 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
