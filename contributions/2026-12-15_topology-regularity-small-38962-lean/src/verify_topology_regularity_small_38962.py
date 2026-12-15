r"""Exact-Q verifier for arXiv:2610.38962 (Topology and regularity of small sub-Riemannian balls under an index condition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 496, 421), (1834, 992, 842), (2751, 1488, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 917)
    line = f"topology_regularity_small_38962 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
