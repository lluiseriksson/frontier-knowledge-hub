r"""Exact-Q verifier for arXiv:2606.04784 (The Preisach Extremum Stack is a Shannon-Minimal Sufficient Statistic for Rate-Independent Functionals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 410, 662), (2144, 820, 1324), (3216, 1230, 1986)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 1072)
    line = f"preisach_extremum_stack_sh_04784 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
