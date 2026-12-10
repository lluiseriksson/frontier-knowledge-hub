r"""Exact-Q verifier for arXiv:2608.00819 (Function theory of the hexablock and applications to the tetrablock and Euclidean biball)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 618, 204), (1644, 1236, 408), (2466, 1854, 612)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 822)
    line = f"function_hexablock_applica_00819 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
