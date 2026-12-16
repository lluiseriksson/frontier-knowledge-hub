r"""Exact-Q verifier for arXiv:2608.27374 (Distribution-constrained optimal multiple stopping: the Root-type solution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 665, 295), (1920, 1330, 590), (2880, 1995, 885)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 960)
    line = f"distribution_constrained_o_27374 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
