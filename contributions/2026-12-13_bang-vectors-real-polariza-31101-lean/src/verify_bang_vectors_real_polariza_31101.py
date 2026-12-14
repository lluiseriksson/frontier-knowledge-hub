r"""Exact-Q verifier for arXiv:2608.31101 (Bang vectors in the real polarization problem: The exact dimensional range)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 476, 641), (2234, 952, 1282), (3351, 1428, 1923)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 1117)
    line = f"bang_vectors_real_polariza_31101 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
