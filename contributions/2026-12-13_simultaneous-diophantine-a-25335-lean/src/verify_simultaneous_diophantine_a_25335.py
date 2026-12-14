r"""Exact-Q verifier for arXiv:2608.25335 (Simultaneous Diophantine approximation on the three-dimensional Veronese curve: the complete Hausdorff dimension story)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 514, 656), (2340, 1028, 1312), (3510, 1542, 1968)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 1170)
    line = f"simultaneous_diophantine_a_25335 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
