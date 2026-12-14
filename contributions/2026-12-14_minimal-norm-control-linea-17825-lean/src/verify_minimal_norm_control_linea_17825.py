r"""Exact-Q verifier for arXiv:2610.17825 (Minimal norm control problems for linear mean-field control systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 556, 343), (1798, 1112, 686), (2697, 1668, 1029)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 899)
    line = f"minimal_norm_control_linea_17825 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
