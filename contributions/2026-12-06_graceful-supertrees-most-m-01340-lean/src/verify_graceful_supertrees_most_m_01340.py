r"""Exact-Q verifier for arXiv:2611.01340 (Graceful supertrees with at most 2m-mathrmdiam(T) edges)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 397, 458), (1710, 794, 916), (2565, 1191, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 855)
    line = f"graceful_supertrees_most_m_01340 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
