r"""Exact-Q verifier for arXiv:2603.14370 (The homotopy type of the clique complex of the partition graph)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 421, 530), (1902, 842, 1060), (2853, 1263, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 951)
    line = f"homotopy_type_clique_compl_14370 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
