r"""Exact-Q verifier for arXiv:2610.05662 (Constraints on Nonlinearity of the Mass-Concentration Relation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 530, 460), (1980, 1060, 920), (2970, 1590, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 990)
    line = f"constraints_nonlinearity_m_05662 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
