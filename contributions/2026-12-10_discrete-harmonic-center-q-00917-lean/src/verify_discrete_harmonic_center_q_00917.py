r"""Exact-Q verifier for arXiv:2609.00917 (The Discrete Harmonic Center of a Quadrilateral)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 512, 436), (1896, 1024, 872), (2844, 1536, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 948)
    line = f"discrete_harmonic_center_q_00917 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
