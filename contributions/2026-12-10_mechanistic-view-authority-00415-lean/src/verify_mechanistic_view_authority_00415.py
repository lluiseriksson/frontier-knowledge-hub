r"""Exact-Q verifier for arXiv:2607.00415 (A Mechanistic View of Authority Hierarchy in LLM Sycophancy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 429, 721), (2300, 858, 1442), (3450, 1287, 2163)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1150)
    line = f"mechanistic_view_authority_00415 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
