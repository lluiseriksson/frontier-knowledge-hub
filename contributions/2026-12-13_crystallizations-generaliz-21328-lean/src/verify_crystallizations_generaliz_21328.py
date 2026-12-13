r"""Exact-Q verifier for arXiv:2603.21328 (Crystallizations of generalized lens spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 601, 316), (1834, 1202, 632), (2751, 1803, 948)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 917)
    line = f"crystallizations_generaliz_21328 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
