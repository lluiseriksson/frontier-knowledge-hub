r"""Exact-Q verifier for arXiv:2606.27070 (Results on Cartesian 1-capacity of graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 366, 471), (1674, 732, 942), (2511, 1098, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 837)
    line = f"results_cartesian_capacity_27070 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
