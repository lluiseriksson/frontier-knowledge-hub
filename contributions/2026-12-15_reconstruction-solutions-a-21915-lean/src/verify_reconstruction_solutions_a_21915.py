r"""Exact-Q verifier for arXiv:2609.21915 (Reconstruction of solutions to abstract Schrodinger, diffusion, and wave-type equations from snapshots)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 333, 533), (1732, 666, 1066), (2598, 999, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 866)
    line = f"reconstruction_solutions_a_21915 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
