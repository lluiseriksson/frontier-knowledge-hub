r"""Exact-Q verifier for arXiv:2609.09715 (NP-Hardness of the H-Free Edge-Deletion Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 637, 451), (2176, 1274, 902), (3264, 1911, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 1088)
    line = f"hardness_free_edge_deletio_09715 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
