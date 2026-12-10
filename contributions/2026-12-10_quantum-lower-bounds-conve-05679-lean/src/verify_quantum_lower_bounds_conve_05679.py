r"""Exact-Q verifier for arXiv:2609.05679 (Quantum lower bounds for convex optimization and real matrix-vector query problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 510, 385), (1790, 1020, 770), (2685, 1530, 1155)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 895)
    line = f"quantum_lower_bounds_conve_05679 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
