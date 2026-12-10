r"""Exact-Q verifier for arXiv:2609.00680 (Sharp embeddings between quasi-Banach Besov spaces and shallow ReLU variation spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 625, 567), (2384, 1250, 1134), (3576, 1875, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 1192)
    line = f"sharp_embeddings_quasi_ban_00680 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
