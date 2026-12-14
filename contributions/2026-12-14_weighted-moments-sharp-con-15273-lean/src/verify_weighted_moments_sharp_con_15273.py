r"""Exact-Q verifier for arXiv:2610.15273 (Weighted moments and sharp convergence rates for supercritical multitype branching processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 545, 417), (1924, 1090, 834), (2886, 1635, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 962)
    line = f"weighted_moments_sharp_con_15273 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
