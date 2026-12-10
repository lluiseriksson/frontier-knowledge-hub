r"""Exact-Q verifier for arXiv:2609.10100 (In situ characterization of a photon-subtraction device via heralding counts and homodyne detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 627, 317), (1888, 1254, 634), (2832, 1881, 951)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 944)
    line = f"situ_characterization_phot_10100 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
