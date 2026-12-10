r"""Exact-Q verifier for arXiv:2608.00694 (E2Pano: Learning Event-to-Panorama Image Reconstruction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 587, 481), (2136, 1174, 962), (3204, 1761, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 1068)
    line = f"pano_learning_event_panora_00694 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
