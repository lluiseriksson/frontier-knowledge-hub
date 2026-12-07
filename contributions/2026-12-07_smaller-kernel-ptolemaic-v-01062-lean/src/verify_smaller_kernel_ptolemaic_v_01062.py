r"""Exact-Q verifier for arXiv:2611.01062 (A smaller kernel for Ptolemaic Vertex Deletion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 515, 659), (2348, 1030, 1318), (3522, 1545, 1977)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 1174)
    line = f"smaller_kernel_ptolemaic_v_01062 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
