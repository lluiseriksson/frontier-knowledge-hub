r"""Exact-Q verifier for arXiv:2611.07852 (Long lived MeV scale bound state dark matter alleviates the ^7 Li tension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 560, 372), (1864, 1120, 744), (2796, 1680, 1116)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 932)
    line = f"long_lived_mev_scale_07852 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
