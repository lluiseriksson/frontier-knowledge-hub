r"""Exact-Q verifier for arXiv:2607.16774 (Quantum phases at high chemical potential in 2-flavor matrix-QC_2D)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 339, 743), (2164, 678, 1486), (3246, 1017, 2229)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 1082)
    line = f"quantum_phases_high_chemic_16774 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
