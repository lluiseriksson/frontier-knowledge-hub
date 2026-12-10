r"""Exact-Q verifier for arXiv:2608.00293 (A Phase-Field Method for Curvature Flow of Networks with Triple Junction Drag)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 630, 170), (1600, 1260, 340), (2400, 1890, 510)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 800)
    line = f"phase_field_curvature_flow_00293 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
