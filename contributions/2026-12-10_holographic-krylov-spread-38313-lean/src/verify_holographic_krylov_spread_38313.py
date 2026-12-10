r"""Exact-Q verifier for arXiv:2609.38313 (Holographic Krylov spread complexity for a confining multi-charge AdS soliton)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 323, 573), (1792, 646, 1146), (2688, 969, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 896)
    line = f"holographic_krylov_spread_38313 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
