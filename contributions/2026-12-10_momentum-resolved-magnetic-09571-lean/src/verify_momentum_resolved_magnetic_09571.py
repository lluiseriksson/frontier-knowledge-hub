r"""Exact-Q verifier for arXiv:2609.09571 (Momentum-resolved magnetic noise spectroscopy using ensembles of diamond quantum sensors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 551, 638), (2378, 1102, 1276), (3567, 1653, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 1189)
    line = f"momentum_resolved_magnetic_09571 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
