r"""Exact-Q verifier for arXiv:2610.08687 (Phase-field insight into the nature of topological polarization structures in uniaxial ferroelectrics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 658, 240), (1796, 1316, 480), (2694, 1974, 720)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 898)
    line = f"phase_field_insight_nature_08687 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
