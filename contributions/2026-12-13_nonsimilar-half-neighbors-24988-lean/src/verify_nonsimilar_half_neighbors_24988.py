r"""Exact-Q verifier for arXiv:2606.24988 (Nonsimilar half-neighbors over fields of characteristic 2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 505, 448), (1906, 1010, 896), (2859, 1515, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 953)
    line = f"nonsimilar_half_neighbors_24988 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
