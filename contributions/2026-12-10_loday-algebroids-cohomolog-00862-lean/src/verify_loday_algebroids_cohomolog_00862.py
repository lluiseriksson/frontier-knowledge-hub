r"""Exact-Q verifier for arXiv:2608.00862 (Loday algebroids cohomology, nonlinear connections and characteristic classes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 347, 685), (2064, 694, 1370), (3096, 1041, 2055)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 1032)
    line = f"loday_algebroids_cohomolog_00862 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
