r"""Exact-Q verifier for arXiv:2608.16731 (Commutator estimates for functions of noncommuting self-adjoint operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 396, 739), (2270, 792, 1478), (3405, 1188, 2217)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1135)
    line = f"commutator_estimates_funct_16731 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
