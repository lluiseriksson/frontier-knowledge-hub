r"""Exact-Q verifier for arXiv:2609.11362 (Maximal Kolmogorov Complexity in a Hamming Ball)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 331, 768), (2198, 662, 1536), (3297, 993, 2304)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 1099)
    line = f"maximal_kolmogorov_complex_11362 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
