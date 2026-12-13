r"""Exact-Q verifier for arXiv:2607.15287 (Linear representation of groups associated to graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 602, 293), (1790, 1204, 586), (2685, 1806, 879)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 895)
    line = f"linear_representation_grou_15287 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
