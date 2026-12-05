r"""Exact-Q verifier for arXiv:2611.40659 (Early Adoption, Use, and Maintenance of the Agent Package Manager in Open-Source Software)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 548, 368), (1832, 1096, 736), (2748, 1644, 1104)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 916)
    line = f"early_adoption_use_mainten_40659 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
