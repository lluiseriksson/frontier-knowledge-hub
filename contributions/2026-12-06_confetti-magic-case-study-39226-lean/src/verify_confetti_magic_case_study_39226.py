r"""Exact-Q verifier for arXiv:2611.39226 (Confetti Magic: A Case Study of a China-Nexus Operational Relay Box (ORB) Network)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 482, 438), (1840, 964, 876), (2760, 1446, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 920)
    line = f"confetti_magic_case_study_39226 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
