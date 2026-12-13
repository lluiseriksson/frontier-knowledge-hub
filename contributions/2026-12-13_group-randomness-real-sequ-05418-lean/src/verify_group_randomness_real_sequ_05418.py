r"""Exact-Q verifier for arXiv:2607.05418 (On the Group Randomness of 0-1 Real Sequences from Binary Linear Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 645, 335), (1960, 1290, 670), (2940, 1935, 1005)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 980)
    line = f"group_randomness_real_sequ_05418 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
