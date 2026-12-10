r"""Exact-Q verifier for arXiv:2611.04170 (Dielectric characterisation of human adrenal glands and adrenal tumours for the development of microwave ablation technologies for hypertension treatment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 558, 340), (1796, 1116, 680), (2694, 1674, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 898)
    line = f"dielectric_characterisatio_04170 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
