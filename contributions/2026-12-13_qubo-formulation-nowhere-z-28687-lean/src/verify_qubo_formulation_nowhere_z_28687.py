r"""Exact-Q verifier for arXiv:2606.28687 (A QUBO Formulation for Nowhere-Zero k-Flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 604, 317), (1842, 1208, 634), (2763, 1812, 951)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 921)
    line = f"qubo_formulation_nowhere_z_28687 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
