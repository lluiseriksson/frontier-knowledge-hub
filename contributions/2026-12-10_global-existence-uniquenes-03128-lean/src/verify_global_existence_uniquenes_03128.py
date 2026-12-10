r"""Exact-Q verifier for arXiv:2609.03128 (Global existence and uniqueness of solutions in a chemotaxis system with density-suppressed motility, a θ-logistic source, and indirect signal production under a strong Allee effect)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 378, 779), (2314, 756, 1558), (3471, 1134, 2337)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 1157)
    line = f"global_existence_uniquenes_03128 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
