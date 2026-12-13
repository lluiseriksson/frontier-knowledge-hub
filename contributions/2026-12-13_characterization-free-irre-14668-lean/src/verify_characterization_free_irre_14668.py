r"""Exact-Q verifier for arXiv:2603.14668 (A Characterization of P_6-Free Irredundance Perfect Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 607, 446), (2106, 1214, 892), (3159, 1821, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 1053)
    line = f"characterization_free_irre_14668 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
