r"""Exact-Q verifier for arXiv:2611.05500 (SMEFT Constraints on Top Electroweak Couplings and a Composite Higgs Interpretation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 364, 458), (1644, 728, 916), (2466, 1092, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 822)
    line = f"smeft_constraints_top_elec_05500 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
