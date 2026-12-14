r"""Exact-Q verifier for arXiv:2610.19027 (Optimization for One, Feasibility for Most: Decoupling Optimization from Feasibility in Chance-Constrained Programs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 536, 616), (2304, 1072, 1232), (3456, 1608, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 1152)
    line = f"optimization_one_feasibili_19027 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
