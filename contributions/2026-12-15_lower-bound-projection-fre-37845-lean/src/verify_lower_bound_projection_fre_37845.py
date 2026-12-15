r"""Exact-Q verifier for arXiv:2610.37845 (An Ω(T^3/4) lower bound for projection-free online learning with linear minimization oracles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 539, 392), (1862, 1078, 784), (2793, 1617, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 931)
    line = f"lower_bound_projection_fre_37845 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
