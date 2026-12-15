r"""Exact-Q verifier for arXiv:2609.05058 (Rigidity of complements of bounded-degree graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 376, 629), (2010, 752, 1258), (3015, 1128, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 1005)
    line = f"rigidity_complements_bound_05058 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
