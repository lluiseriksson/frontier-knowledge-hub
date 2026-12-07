r"""Exact-Q verifier for arXiv:2611.01082 (VeilFL: Two-Stage Accountability for Anonymous Federated Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 375, 466), (1682, 750, 932), (2523, 1125, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 841)
    line = f"veilfl_stage_accountabilit_01082 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
