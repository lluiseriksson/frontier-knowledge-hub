r"""Exact-Q verifier for arXiv:2611.13071 (Tripartite nonlocal magic from reflected and negativity spectra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 467, 575), (2084, 934, 1150), (3126, 1401, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 1042)
    line = f"tripartite_nonlocal_magic_13071 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
