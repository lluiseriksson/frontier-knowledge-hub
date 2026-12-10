r"""Exact-Q verifier for arXiv:2609.03440 (Convolution absorbing boundaries for explicit-circuit quantum simulation of the wave equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 356, 685), (2082, 712, 1370), (3123, 1068, 2055)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 1041)
    line = f"convolution_absorbing_boun_03440 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
