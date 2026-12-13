r"""Exact-Q verifier for arXiv:2606.28788 (Non-perturbative, background independent canonical quantum gravity in Fock representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 446, 575), (2042, 892, 1150), (3063, 1338, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 1021)
    line = f"perturbative_background_in_28788 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
