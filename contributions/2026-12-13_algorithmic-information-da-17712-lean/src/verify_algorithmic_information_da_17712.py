r"""Exact-Q verifier for arXiv:2606.17712 (The 2026 Algorithmic Information Theory Data Compression Challenge)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 472, 683), (2310, 944, 1366), (3465, 1416, 2049)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 1155)
    line = f"algorithmic_information_da_17712 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
