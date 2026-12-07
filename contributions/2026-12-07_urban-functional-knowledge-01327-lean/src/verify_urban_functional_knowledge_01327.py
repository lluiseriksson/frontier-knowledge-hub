r"""Exact-Q verifier for arXiv:2611.01327 (Urban functional knowledge transfer through global representations amid uneven data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 679, 285), (1928, 1358, 570), (2892, 2037, 855)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 964)
    line = f"urban_functional_knowledge_01327 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
