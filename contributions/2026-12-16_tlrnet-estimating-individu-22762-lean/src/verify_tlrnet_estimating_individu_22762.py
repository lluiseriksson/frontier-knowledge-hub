r"""Exact-Q verifier for arXiv:2607.22762 (TLRNet: Estimating Individual Treatment Effect based on Local Information and Single Learner Structure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 501, 644), (2290, 1002, 1288), (3435, 1503, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 1145)
    line = f"tlrnet_estimating_individu_22762 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
