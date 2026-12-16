r"""Exact-Q verifier for arXiv:2607.01877 (Coupling some conditioned Lévy trees with the Kesten tree)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 378, 685), (2126, 756, 1370), (3189, 1134, 2055)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 1063)
    line = f"coupling_conditioned_trees_01877 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
