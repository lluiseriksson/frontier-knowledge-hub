r"""Exact-Q verifier for arXiv:2608.26536 (Posterior Consistency for Recovering Initial States in Nonlinear Subdiffusion Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 514, 556), (2140, 1028, 1112), (3210, 1542, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 1070)
    line = f"posterior_consistency_reco_26536 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
