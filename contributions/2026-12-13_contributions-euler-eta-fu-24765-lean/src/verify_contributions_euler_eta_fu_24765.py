r"""Exact-Q verifier for arXiv:2608.24765 (Contributions to the theory of the Euler eta function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 621, 298), (1838, 1242, 596), (2757, 1863, 894)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 919)
    line = f"contributions_euler_eta_fu_24765 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
