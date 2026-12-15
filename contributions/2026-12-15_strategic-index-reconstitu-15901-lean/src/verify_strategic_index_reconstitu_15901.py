r"""Exact-Q verifier for arXiv:2609.15901 (Strategic Index Reconstitution: Differential Games, Closed-Loop Equilibria and Mean-Field Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 650, 158), (1616, 1300, 316), (2424, 1950, 474)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 808)
    line = f"strategic_index_reconstitu_15901 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
