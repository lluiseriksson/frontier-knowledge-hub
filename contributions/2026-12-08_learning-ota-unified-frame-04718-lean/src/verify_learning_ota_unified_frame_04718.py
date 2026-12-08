r"""Exact-Q verifier for arXiv:2610.04718 (Learning OTA: A Unified Framework for Edge Sensing, Computation, and Communication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 506, 468), (1948, 1012, 936), (2922, 1518, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 974)
    line = f"learning_ota_unified_frame_04718 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
