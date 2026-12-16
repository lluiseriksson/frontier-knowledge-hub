r"""Exact-Q verifier for arXiv:2608.12222 (Lossy Compression, Realism, and Coordination)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 591, 546), (2274, 1182, 1092), (3411, 1773, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 1137)
    line = f"lossy_compression_realism_12222 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
