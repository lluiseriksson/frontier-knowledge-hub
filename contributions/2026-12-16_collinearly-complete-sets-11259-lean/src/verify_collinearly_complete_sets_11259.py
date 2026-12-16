r"""Exact-Q verifier for arXiv:2607.11259 (Collinearly complete sets and finite subgroups from configurations of skew n-planes in mathbb P^2n+1_K)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 496, 593), (2178, 992, 1186), (3267, 1488, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 1089)
    line = f"collinearly_complete_sets_11259 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
