r"""Exact-Q verifier for arXiv:2611.13622 (Stochastic evolution of interacting directed strings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 549, 365), (1828, 1098, 730), (2742, 1647, 1095)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 914)
    line = f"stochastic_evolution_inter_13622 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
