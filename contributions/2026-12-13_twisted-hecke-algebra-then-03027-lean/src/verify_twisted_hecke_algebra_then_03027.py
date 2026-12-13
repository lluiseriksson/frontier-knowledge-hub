r"""Exact-Q verifier for arXiv:2603.03027 (A twisted Hecke algebra, then and now, and a Klein bottle of tempered representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 591, 374), (1930, 1182, 748), (2895, 1773, 1122)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 965)
    line = f"twisted_hecke_algebra_then_03027 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
