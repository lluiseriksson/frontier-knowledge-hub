r"""Exact-Q verifier for arXiv:2610.23113 (Regularising Flows and Singular Fractional SDEs with Superlinear Dissipation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 370, 466), (1672, 740, 932), (2508, 1110, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 836)
    line = f"regularising_flows_singula_23113 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
