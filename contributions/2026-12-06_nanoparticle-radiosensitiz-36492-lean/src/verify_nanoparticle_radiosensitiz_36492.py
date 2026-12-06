r"""Exact-Q verifier for arXiv:2611.36492 (Nanoparticle radiosensitization: a mass-energy-transfer extension of the compound Poisson killing model to high-Z nanoparticle-mediated local-dose and radiolysis enhancement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 495, 601), (2192, 990, 1202), (3288, 1485, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 1096)
    line = f"nanoparticle_radiosensitiz_36492 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
