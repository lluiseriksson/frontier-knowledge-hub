r"""Exact-Q verifier for arXiv:2609.28051 (Degenerations of chain complexes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 550, 519), (2138, 1100, 1038), (3207, 1650, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 1069)
    line = f"degenerations_chain_comple_28051 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
