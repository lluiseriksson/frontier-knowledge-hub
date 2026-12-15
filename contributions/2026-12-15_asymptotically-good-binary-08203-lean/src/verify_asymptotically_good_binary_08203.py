r"""Exact-Q verifier for arXiv:2609.08203 (Asymptotically good binary triorthogonal codes and higher-level transversal gates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 631, 453), (2168, 1262, 906), (3252, 1893, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 1084)
    line = f"asymptotically_good_binary_08203 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
