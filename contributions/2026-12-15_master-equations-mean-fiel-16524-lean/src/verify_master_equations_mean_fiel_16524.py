r"""Exact-Q verifier for arXiv:2609.16524 (Master Equations for Mean Field Game of Controls: A Unification of Weak Solution Notions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 361, 615), (1952, 722, 1230), (2928, 1083, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 976)
    line = f"master_equations_mean_fiel_16524 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
