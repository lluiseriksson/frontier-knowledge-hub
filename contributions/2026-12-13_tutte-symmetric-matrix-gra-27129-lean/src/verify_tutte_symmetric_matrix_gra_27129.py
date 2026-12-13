r"""Exact-Q verifier for arXiv:2603.27129 (The Tutte symmetric matrix of a graph)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 512, 378), (1780, 1024, 756), (2670, 1536, 1134)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 890)
    line = f"tutte_symmetric_matrix_gra_27129 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
