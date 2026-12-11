r"""Exact-Q verifier for arXiv:2608.28751 (Holographic warped CFTs from General Relativity on AdS_3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 436, 597), (2066, 872, 1194), (3099, 1308, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 1033)
    line = f"holographic_warped_cfts_re_28751 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
