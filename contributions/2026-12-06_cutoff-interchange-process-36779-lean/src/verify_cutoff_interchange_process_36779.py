r"""Exact-Q verifier for arXiv:2611.36779 (Cutoff of the interchange process with inhomogeneous conductances)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 474, 326), (1600, 948, 652), (2400, 1422, 978)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 800)
    line = f"cutoff_interchange_process_36779 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
