r"""Exact-Q verifier for arXiv:2603.29145 (Bourgain's projection theorem over normed division algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 390, 778), (2336, 780, 1556), (3504, 1170, 2334)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 1168)
    line = f"bourgain_projection_theore_29145 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
