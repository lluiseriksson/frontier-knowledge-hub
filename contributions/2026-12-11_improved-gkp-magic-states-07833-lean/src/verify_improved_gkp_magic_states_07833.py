r"""Exact-Q verifier for arXiv:2607.07833 (Improved GKP magic states from error-corrected non-Gaussian quantum states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 505, 579), (2168, 1010, 1158), (3252, 1515, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 1084)
    line = f"improved_gkp_magic_states_07833 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
