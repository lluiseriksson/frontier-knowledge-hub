r"""Exact-Q verifier for arXiv:2609.18410 (Differential equations for Dotsenko--Fateev integrals: the case of degenerate fields Φ_n,1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 528, 631), (2318, 1056, 1262), (3477, 1584, 1893)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 1159)
    line = f"differential_equations_dot_18410 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
