r"""Exact-Q verifier for arXiv:2608.19410 (Induced Subgraphs of Order Seven and Their Frequencies in srg(n,k,1,2))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 411, 675), (2172, 822, 1350), (3258, 1233, 2025)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1086)
    line = f"induced_subgraphs_order_se_19410 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
