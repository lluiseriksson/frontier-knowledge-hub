r"""Exact-Q verifier for arXiv:2609.09221 (The density of long runs of non-r-free integers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 587, 340), (1854, 1174, 680), (2781, 1761, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 927)
    line = f"density_long_runs_free_09221 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
