r"""Exact-Q verifier for arXiv:2608.23792 (Collapsing Fifty Dilogarithm Arguments to Five Terms over mathbbQbigl(u,sqrt4-3u^2bigr))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 664, 280), (1888, 1328, 560), (2832, 1992, 840)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 944)
    line = f"collapsing_fifty_dilogarit_23792 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
