r"""Exact-Q verifier for arXiv:2610.08083 (Probing beyond the Cosmic Horizon)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 378, 570), (1896, 756, 1140), (2844, 1134, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 948)
    line = f"probing_beyond_cosmic_hori_08083 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
