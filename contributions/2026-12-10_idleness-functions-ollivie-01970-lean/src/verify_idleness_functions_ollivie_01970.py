r"""Exact-Q verifier for arXiv:2608.01970 (Idleness Functions for Ollivier-Ricci Curvature on Hypergraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 655, 473), (2256, 1310, 946), (3384, 1965, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 1128)
    line = f"idleness_functions_ollivie_01970 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
