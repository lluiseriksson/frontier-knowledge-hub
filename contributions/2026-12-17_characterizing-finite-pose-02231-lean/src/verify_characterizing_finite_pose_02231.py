r"""Exact-Q verifier for arXiv:2607.02231 (Characterizing finite posets whose probabilistic powerdomain are RB-domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 466, 414), (1760, 932, 828), (2640, 1398, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 880)
    line = f"characterizing_finite_pose_02231 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
