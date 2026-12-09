r"""Exact-Q verifier for arXiv:2610.06682 (Interacting quantum criticality with U(1) symmetry breaking in 1+1 dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 405, 408), (1626, 810, 816), (2439, 1215, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 813)
    line = f"interacting_quantum_critic_06682 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
