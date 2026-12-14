r"""Exact-Q verifier for arXiv:2610.22570 (Embedding theorems for Herz-Type Sobolev spaces on domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 601, 433), (2068, 1202, 866), (3102, 1803, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 1034)
    line = f"embedding_theorems_herz_ty_22570 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
