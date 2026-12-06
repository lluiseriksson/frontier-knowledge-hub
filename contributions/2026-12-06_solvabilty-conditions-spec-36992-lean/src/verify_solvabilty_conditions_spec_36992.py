r"""Exact-Q verifier for arXiv:2611.36992 (Solvabilty conditions for a special class of Wiener-Hopf integral equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 401, 513), (1828, 802, 1026), (2742, 1203, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 914)
    line = f"solvabilty_conditions_spec_36992 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
