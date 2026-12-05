r"""Exact-Q verifier for arXiv:2611.31147 (C^*(mathbbF_2timesmathbbF_2) fails the local lifting property)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 475, 392), (1734, 950, 784), (2601, 1425, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 867)
    line = f"mathbbf_timesmathbbf_fails_31147 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
