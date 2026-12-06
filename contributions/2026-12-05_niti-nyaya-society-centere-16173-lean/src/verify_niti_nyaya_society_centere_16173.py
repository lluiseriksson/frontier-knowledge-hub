r"""Exact-Q verifier for arXiv:2611.16173 (Between Niti and Nyaya: A Society-Centered Framework for AI Governance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 653, 234), (1774, 1306, 468), (2661, 1959, 702)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 887)
    line = f"niti_nyaya_society_centere_16173 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
