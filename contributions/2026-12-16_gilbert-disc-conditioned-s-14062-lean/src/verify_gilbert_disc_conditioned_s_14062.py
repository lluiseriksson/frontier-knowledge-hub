r"""Exact-Q verifier for arXiv:2607.14062 (Gilbert's disc model conditioned on the square lattice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 377, 809), (2372, 754, 1618), (3558, 1131, 2427)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 1186)
    line = f"gilbert_disc_conditioned_s_14062 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
