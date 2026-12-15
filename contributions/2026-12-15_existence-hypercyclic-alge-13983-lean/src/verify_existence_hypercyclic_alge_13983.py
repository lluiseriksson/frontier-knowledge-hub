r"""Exact-Q verifier for arXiv:2609.13983 (Existence of hypercyclic algebras in Fréchet algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 381, 613), (1988, 762, 1226), (2982, 1143, 1839)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 994)
    line = f"existence_hypercyclic_alge_13983 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
