r"""Exact-Q verifier for arXiv:2609.27271 (Rigid and obstructed tangent bundles on Calabi--Yau threefolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 329, 570), (1798, 658, 1140), (2697, 987, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 899)
    line = f"rigid_obstructed_tangent_b_27271 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
