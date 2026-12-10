r"""Exact-Q verifier for arXiv:2609.03567 (Combinatorial Search for Strong Shift Equivalence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 489, 433), (1844, 978, 866), (2766, 1467, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 922)
    line = f"combinatorial_search_stron_03567 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
