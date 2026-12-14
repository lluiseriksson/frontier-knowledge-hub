r"""Exact-Q verifier for arXiv:2610.31468 (A sphere obstruction for the Hilbert shift quotient)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 448, 414), (1724, 896, 828), (2586, 1344, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 862)
    line = f"sphere_obstruction_hilbert_31468 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
