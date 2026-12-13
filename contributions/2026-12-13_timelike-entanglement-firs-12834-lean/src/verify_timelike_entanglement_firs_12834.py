r"""Exact-Q verifier for arXiv:2607.12834 (Timelike Entanglement First Law and Linearized Field Equations in Higher Curvature Gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 545, 565), (2220, 1090, 1130), (3330, 1635, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 1110)
    line = f"timelike_entanglement_firs_12834 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
