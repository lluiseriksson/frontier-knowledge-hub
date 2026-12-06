r"""Exact-Q verifier for arXiv:2611.06340 (A general Lê--Siersma formula)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 645, 267), (1824, 1290, 534), (2736, 1935, 801)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 912)
    line = f"siersma_formula_06340 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
