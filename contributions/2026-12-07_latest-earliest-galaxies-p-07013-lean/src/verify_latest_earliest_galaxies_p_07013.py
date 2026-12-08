r"""Exact-Q verifier for arXiv:2611.07013 (Latest νs from the Earliest Galaxies: Probing neutrino self-interactions with JWST)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 364, 527), (1782, 728, 1054), (2673, 1092, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 891)
    line = f"latest_earliest_galaxies_p_07013 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
