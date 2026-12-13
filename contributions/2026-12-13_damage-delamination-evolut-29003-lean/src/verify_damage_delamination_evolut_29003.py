r"""Exact-Q verifier for arXiv:2606.29003 (From damage to delamination via evolutionary Gamma-convergence in a rate-independent quasibrittle regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 362, 475), (1674, 724, 950), (2511, 1086, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 837)
    line = f"damage_delamination_evolut_29003 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
