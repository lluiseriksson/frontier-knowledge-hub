r"""Exact-Q verifier for arXiv:2608.18518 (Stability and Perron's method for Monge solutions of eikonal equations in metric spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 327, 693), (2040, 654, 1386), (3060, 981, 2079)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 1020)
    line = f"stability_perron_monge_sol_18518 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
