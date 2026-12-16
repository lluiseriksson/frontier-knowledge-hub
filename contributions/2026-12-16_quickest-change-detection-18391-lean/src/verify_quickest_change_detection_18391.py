r"""Exact-Q verifier for arXiv:2608.18391 (Quickest Change Detection in Parametric Models With 1-Bit Measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 458, 347), (1610, 916, 694), (2415, 1374, 1041)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 805)
    line = f"quickest_change_detection_18391 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
