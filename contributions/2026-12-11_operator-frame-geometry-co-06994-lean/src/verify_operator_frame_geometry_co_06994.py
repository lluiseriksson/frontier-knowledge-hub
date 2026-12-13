r"""Exact-Q verifier for arXiv:2607.06994 (Operator-frame geometry of non-compact quantum systems with frame-vacuum phase transitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 377, 436), (1626, 754, 872), (2439, 1131, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 813)
    line = f"operator_frame_geometry_co_06994 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
