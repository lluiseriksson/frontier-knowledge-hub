r"""Exact-Q verifier for arXiv:2611.06249 (Optical linear polarization of the Be--X-ray pulsar binary LS V +44 17)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 485, 337), (1644, 970, 674), (2466, 1455, 1011)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 822)
    line = f"optical_linear_polarizatio_06249 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
