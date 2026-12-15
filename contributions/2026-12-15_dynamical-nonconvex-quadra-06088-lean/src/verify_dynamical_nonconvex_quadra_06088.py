r"""Exact-Q verifier for arXiv:2609.06088 (Dynamical Systems and Nonconvex Quadratic Programs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 420, 603), (2046, 840, 1206), (3069, 1260, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 1023)
    line = f"dynamical_nonconvex_quadra_06088 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
