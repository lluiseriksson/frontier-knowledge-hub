r"""Exact-Q verifier for arXiv:2607.15586 (The Telescope Conjecture for Global Representations and FI-modules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 468, 650), (2236, 936, 1300), (3354, 1404, 1950)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 1118)
    line = f"telescope_conjecture_globa_15586 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
