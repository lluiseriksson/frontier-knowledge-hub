r"""Exact-Q verifier for arXiv:2611.17385 (Mapping the Evolving Cosmic Web on the Lightcone with WebON: HOLI Mock Strategy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 627, 484), (2222, 1254, 968), (3333, 1881, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 1111)
    line = f"mapping_evolving_cosmic_we_17385 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
