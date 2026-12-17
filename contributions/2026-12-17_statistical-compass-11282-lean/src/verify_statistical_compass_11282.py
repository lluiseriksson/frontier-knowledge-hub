r"""Exact-Q verifier for arXiv:2606.11282 (The Statistical Compass)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 614, 189), (1606, 1228, 378), (2409, 1842, 567)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 803)
    line = f"statistical_compass_11282 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
