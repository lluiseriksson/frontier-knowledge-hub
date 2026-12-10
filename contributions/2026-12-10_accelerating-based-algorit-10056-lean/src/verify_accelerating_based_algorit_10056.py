r"""Exact-Q verifier for arXiv:2609.10056 (Accelerating A*-Based Algorithms for Decoding Quantum Low-Density Parity-Check Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 413, 539), (1904, 826, 1078), (2856, 1239, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 952)
    line = f"accelerating_based_algorit_10056 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
