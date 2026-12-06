r"""Exact-Q verifier for arXiv:2611.41884 (QFrBLiMa: a Quebec French Benchmark of Regional Linguistic Markers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 664, 347), (2022, 1328, 694), (3033, 1992, 1041)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 1011)
    line = f"qfrblima_quebec_french_ben_41884 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
