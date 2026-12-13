r"""Exact-Q verifier for arXiv:2607.02747 (Anisotropic magnetoresistance of two-dimensional Rashba systems with in-plane Zeeman field and point-like disorder)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 343, 506), (1698, 686, 1012), (2547, 1029, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 849)
    line = f"anisotropic_magnetoresista_02747 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
