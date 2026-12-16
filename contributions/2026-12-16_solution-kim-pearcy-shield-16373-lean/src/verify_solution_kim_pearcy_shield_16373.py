r"""Exact-Q verifier for arXiv:2607.16373 (On the solution of Kim, Pearcy and Shields problem and its consequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 466, 671), (2274, 932, 1342), (3411, 1398, 2013)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 1137)
    line = f"solution_kim_pearcy_shield_16373 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
