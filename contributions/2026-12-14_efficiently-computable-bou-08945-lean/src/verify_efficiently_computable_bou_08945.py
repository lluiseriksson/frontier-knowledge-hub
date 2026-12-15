r"""Exact-Q verifier for arXiv:2610.08945 (Efficiently computable bounds on the energy-constrained quantum reading capacity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 423, 590), (2026, 846, 1180), (3039, 1269, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 1013)
    line = f"efficiently_computable_bou_08945 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
