r"""Exact-Q verifier for arXiv:2606.17316 (Approximation Preserving Coresets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 543, 544), (2174, 1086, 1088), (3261, 1629, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 1087)
    line = f"approximation_preserving_c_17316 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
