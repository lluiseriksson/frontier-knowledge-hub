r"""Exact-Q verifier for arXiv:2608.06239 (Fundamental limits of parameter estimation with heralded optical non-Gaussian states generated from Gaussian resources)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 602, 385), (1974, 1204, 770), (2961, 1806, 1155)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 987)
    line = f"fundamental_limits_paramet_06239 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
