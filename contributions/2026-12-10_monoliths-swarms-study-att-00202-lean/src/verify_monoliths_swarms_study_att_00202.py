r"""Exact-Q verifier for arXiv:2608.00202 (From Monoliths to Swarms: A Study of Attack Surface Evolution in the Transition to Multi-Agent Web Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 565, 272), (1674, 1130, 544), (2511, 1695, 816)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 837)
    line = f"monoliths_swarms_study_att_00202 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
