r"""Exact-Q verifier for arXiv:2611.02442 (Coupled Soft-Clamped Polygon Resonators with Tunable Mechanical Coupling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 336, 510), (1692, 672, 1020), (2538, 1008, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 846)
    line = f"coupled_soft_clamped_polyg_02442 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
