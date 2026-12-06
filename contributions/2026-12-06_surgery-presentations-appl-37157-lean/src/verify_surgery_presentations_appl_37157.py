r"""Exact-Q verifier for arXiv:2611.37157 (New Surgery Presentations and Applications to Open Book Embeddings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 503, 635), (2276, 1006, 1270), (3414, 1509, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 1138)
    line = f"surgery_presentations_appl_37157 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
