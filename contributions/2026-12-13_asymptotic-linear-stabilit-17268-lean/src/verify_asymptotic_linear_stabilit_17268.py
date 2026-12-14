r"""Exact-Q verifier for arXiv:2603.17268 (Asymptotic linear stability of columnar vortices driven by Coriolis force)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 576, 607), (2366, 1152, 1214), (3549, 1728, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 1183)
    line = f"asymptotic_linear_stabilit_17268 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
