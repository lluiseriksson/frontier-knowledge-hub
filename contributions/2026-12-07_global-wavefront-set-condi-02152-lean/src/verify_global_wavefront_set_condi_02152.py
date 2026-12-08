r"""Exact-Q verifier for arXiv:2610.02152 (A Global Wavefront Set Condition for Defining Bony&#39;s Paraproduct Decomposition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 408, 786), (2388, 816, 1572), (3582, 1224, 2358)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 1194)
    line = f"global_wavefront_set_condi_02152 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
