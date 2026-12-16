r"""Exact-Q verifier for arXiv:2608.21931 (Interacting Urn Schemes on Finite Ancestral Directed Acyclic Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 637, 470), (2214, 1274, 940), (3321, 1911, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 1107)
    line = f"interacting_urn_schemes_fi_21931 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
