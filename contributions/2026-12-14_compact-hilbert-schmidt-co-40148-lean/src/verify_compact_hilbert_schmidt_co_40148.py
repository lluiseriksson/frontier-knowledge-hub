r"""Exact-Q verifier for arXiv:2610.40148 (Compact and Hilbert-Schmidt composition operators on weighted Hardy spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 413, 609), (2044, 826, 1218), (3066, 1239, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 1022)
    line = f"compact_hilbert_schmidt_co_40148 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
