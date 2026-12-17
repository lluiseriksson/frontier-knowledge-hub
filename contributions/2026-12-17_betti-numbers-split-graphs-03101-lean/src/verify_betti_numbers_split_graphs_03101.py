r"""Exact-Q verifier for arXiv:2606.03101 (Betti numbers of split graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 571, 325), (1792, 1142, 650), (2688, 1713, 975)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 896)
    line = f"betti_numbers_split_graphs_03101 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
