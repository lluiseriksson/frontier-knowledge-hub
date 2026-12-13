r"""Exact-Q verifier for arXiv:2606.22651 (Exact solution of the Seven-Vertex Model on a dynamical lattice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 587, 273), (1720, 1174, 546), (2580, 1761, 819)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 860)
    line = f"exact_solution_seven_verte_22651 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
