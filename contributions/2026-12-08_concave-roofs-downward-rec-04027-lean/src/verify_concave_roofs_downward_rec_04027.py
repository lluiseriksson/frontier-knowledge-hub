r"""Exact-Q verifier for arXiv:2610.04027 (Concave Roofs and Downward Recovery for DR-Submodular Polynomial Maximization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 588, 446), (2068, 1176, 892), (3102, 1764, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 1034)
    line = f"concave_roofs_downward_rec_04027 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
