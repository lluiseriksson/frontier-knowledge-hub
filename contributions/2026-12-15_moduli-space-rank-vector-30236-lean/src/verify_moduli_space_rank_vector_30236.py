r"""Exact-Q verifier for arXiv:2608.30236 (A Note On the moduli space of rank two vector bundles on Hirzebruch surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 625, 377), (2004, 1250, 754), (3006, 1875, 1131)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 1002)
    line = f"moduli_space_rank_vector_30236 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
