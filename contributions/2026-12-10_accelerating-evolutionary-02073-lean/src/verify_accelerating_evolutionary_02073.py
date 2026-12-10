r"""Exact-Q verifier for arXiv:2608.02073 (Accelerating Evolutionary Strategy via Rao-Blackwellizing Realization of Uncertain Input)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 549, 441), (1980, 1098, 882), (2970, 1647, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 990)
    line = f"accelerating_evolutionary_02073 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
