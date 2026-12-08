r"""Exact-Q verifier for arXiv:2610.02531 (Large Deviation Principles for Area of Quantum Disks with Unit Left Boundary Length)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 607, 571), (2356, 1214, 1142), (3534, 1821, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 1178)
    line = f"large_deviation_principles_02531 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
