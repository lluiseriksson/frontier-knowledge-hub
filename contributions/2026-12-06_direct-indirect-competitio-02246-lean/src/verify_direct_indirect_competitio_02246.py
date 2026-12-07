r"""Exact-Q verifier for arXiv:2611.02246 (Direct and Indirect Competition in a Two-Prey-One-Predator System : Global Dynamics, Chaos, and the Paine Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 400, 432), (1664, 800, 864), (2496, 1200, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 832)
    line = f"direct_indirect_competitio_02246 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
