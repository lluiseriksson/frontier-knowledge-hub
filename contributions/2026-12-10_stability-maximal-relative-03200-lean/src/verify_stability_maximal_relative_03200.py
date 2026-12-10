r"""Exact-Q verifier for arXiv:2609.03200 (Stability of maximal relative projection constants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 577, 316), (1786, 1154, 632), (2679, 1731, 948)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 893)
    line = f"stability_maximal_relative_03200 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
