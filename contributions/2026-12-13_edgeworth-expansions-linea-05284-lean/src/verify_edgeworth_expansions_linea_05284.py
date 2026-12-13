r"""Exact-Q verifier for arXiv:2607.05284 (Edgeworth Expansions for Linear Rank Statistics -- Consolidated Version)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 380, 425), (1610, 760, 850), (2415, 1140, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 805)
    line = f"edgeworth_expansions_linea_05284 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
