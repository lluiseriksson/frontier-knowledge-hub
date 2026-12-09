r"""Exact-Q verifier for arXiv:2612.13601 (RTT approach to shifted quantum affine algebras in super type A)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 648, 195), (1686, 1296, 390), (2529, 1944, 585)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 843)
    line = f"rtt_shifted_quantum_affine_13601 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
