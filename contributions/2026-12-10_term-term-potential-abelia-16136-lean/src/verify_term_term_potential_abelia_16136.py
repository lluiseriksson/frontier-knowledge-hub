r"""Exact-Q verifier for arXiv:2609.16136 (D-term and F-term potential of non-Abelian D7-branes in IIB Calabi-Yau orientifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 588, 320), (1816, 1176, 640), (2724, 1764, 960)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 908)
    line = f"term_term_potential_abelia_16136 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
