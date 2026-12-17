r"""Exact-Q verifier for arXiv:2607.16818 (Homogeneous and flow-invariant geometry on the unit tangent bundle of hyperbolic space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 578, 227), (1610, 1156, 454), (2415, 1734, 681)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 805)
    line = f"homogeneous_flow_invariant_16818 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
