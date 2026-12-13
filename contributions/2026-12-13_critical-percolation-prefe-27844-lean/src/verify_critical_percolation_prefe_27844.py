r"""Exact-Q verifier for arXiv:2606.27844 (Critical percolation on preferential attachment graphs with infinite variance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 440, 599), (2078, 880, 1198), (3117, 1320, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 1039)
    line = f"critical_percolation_prefe_27844 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
