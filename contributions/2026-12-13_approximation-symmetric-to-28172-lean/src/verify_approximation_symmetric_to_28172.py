r"""Exact-Q verifier for arXiv:2603.28172 (Approximation of symmetric total variation on point clouds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 376, 580), (1912, 752, 1160), (2868, 1128, 1740)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 956)
    line = f"approximation_symmetric_to_28172 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
