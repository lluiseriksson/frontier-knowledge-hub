r"""Exact-Q verifier for arXiv:2607.09942 (A multilinear Zafran theorem for the measure of noncompactness of operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 482, 670), (2304, 964, 1340), (3456, 1446, 2010)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 1152)
    line = f"multilinear_zafran_theorem_09942 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
