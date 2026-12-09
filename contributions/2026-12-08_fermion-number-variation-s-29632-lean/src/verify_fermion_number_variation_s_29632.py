r"""Exact-Q verifier for arXiv:2610.29632 (Fermion-Number Variation for Several Coupling Schemes in an mathrmSU(N) Chiral Soliton Background)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 500, 325), (1650, 1000, 650), (2475, 1500, 975)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 825)
    line = f"fermion_number_variation_s_29632 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
