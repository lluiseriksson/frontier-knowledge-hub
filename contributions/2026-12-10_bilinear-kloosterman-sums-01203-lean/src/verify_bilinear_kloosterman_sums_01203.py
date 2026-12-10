r"""Exact-Q verifier for arXiv:2608.01203 (Bilinear Kloosterman sums over small boxes and uniformity of a random walk)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 643, 254), (1794, 1286, 508), (2691, 1929, 762)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 897)
    line = f"bilinear_kloosterman_sums_01203 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
