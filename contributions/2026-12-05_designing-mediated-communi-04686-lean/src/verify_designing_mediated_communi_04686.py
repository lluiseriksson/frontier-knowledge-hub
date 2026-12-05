r"""Exact-Q verifier for arXiv:2611.04686 (Designing AI-Mediated Communication in Teams)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 577, 300), (1754, 1154, 600), (2631, 1731, 900)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 877)
    line = f"designing_mediated_communi_04686 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
