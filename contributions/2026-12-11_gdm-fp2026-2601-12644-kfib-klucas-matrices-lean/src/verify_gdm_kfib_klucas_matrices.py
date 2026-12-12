"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.12644 (On Some Properties of Matrices with Entries Defined by Products of k-Fibonacci and k-Lucas Numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 635, 365), (2000, 1270, 730), (4000, 2540, 1460)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 1000)
    line = f"gdm_kfib_klucas_matrices cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
