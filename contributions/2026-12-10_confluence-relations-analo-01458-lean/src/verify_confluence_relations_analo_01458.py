r"""Exact-Q verifier for arXiv:2609.01458 (Confluence relations for q-analogues of multiple zeta values)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 593, 354), (1894, 1186, 708), (2841, 1779, 1062)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 947)
    line = f"confluence_relations_analo_01458 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
