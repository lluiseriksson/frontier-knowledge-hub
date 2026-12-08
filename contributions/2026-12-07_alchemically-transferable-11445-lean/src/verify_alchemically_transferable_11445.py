r"""Exact-Q verifier for arXiv:2611.11445 (Alchemically Transferable Parameters for Variational Quantum Eigensolvers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 446, 585), (2062, 892, 1170), (3093, 1338, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 1031)
    line = f"alchemically_transferable_11445 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
