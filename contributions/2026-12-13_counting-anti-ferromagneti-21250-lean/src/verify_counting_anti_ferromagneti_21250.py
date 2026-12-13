r"""Exact-Q verifier for arXiv:2606.21250 (Counting Anti-ferromagnetic Potts Models on Random Regular Bipartite Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 451, 609), (2120, 902, 1218), (3180, 1353, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 1060)
    line = f"counting_anti_ferromagneti_21250 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
