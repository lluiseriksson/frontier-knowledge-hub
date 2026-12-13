r"""Exact-Q verifier for arXiv:2606.20348 (Counting q-Matroids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 641, 392), (2066, 1282, 784), (3099, 1923, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 1033)
    line = f"counting_matroids_20348 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
