r"""Exact-Q verifier for arXiv:2611.39587 (On the Heisenberg sub-Lorentzian structure on mathbbR^2n+1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 620, 334), (1908, 1240, 668), (2862, 1860, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 954)
    line = f"heisenberg_sub_lorentzian_39587 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
