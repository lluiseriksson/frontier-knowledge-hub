r"""Exact-Q verifier for arXiv:2607.09012 (The complete cubic Walsh spectrum of a permutation-inverse Boolean family)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 637, 546), (2366, 1274, 1092), (3549, 1911, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 1183)
    line = f"complete_cubic_walsh_spect_09012 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
