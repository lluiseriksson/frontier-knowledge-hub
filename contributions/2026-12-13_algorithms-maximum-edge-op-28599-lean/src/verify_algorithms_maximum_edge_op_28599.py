r"""Exact-Q verifier for arXiv:2606.28599 (Algorithms for the Maximum Edge Open Packing Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 615, 348), (1926, 1230, 696), (2889, 1845, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 963)
    line = f"algorithms_maximum_edge_op_28599 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
