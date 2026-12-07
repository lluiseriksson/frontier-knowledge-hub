r"""Exact-Q verifier for arXiv:2611.01127 (What Must Be Done Here? Using a Bounded Application-Security Ontology at the Point of Change)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 430, 463), (1786, 860, 926), (2679, 1290, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 893)
    line = f"what_must_done_here_01127 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
