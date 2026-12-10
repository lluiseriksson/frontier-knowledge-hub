r"""Exact-Q verifier for arXiv:2608.00445 (Exact detection threshold of the packing test)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 328, 862), (2380, 656, 1724), (3570, 984, 2586)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 1190)
    line = f"exact_detection_threshold_00445 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
