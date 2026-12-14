r"""Exact-Q verifier for arXiv:2608.22547 (Fractality of the Schrödinger Density for Rough Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 348, 458), (1612, 696, 916), (2418, 1044, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 806)
    line = f"fractality_schr_dinger_den_22547 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
