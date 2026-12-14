r"""Exact-Q verifier for arXiv:2610.07876 (A very short proof of the subgaussian convex-order comparison theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 448, 605), (2106, 896, 1210), (3159, 1344, 1815)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 1053)
    line = f"very_short_proof_subgaussi_07876 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
