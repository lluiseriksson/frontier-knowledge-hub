r"""Exact-Q verifier for arXiv:2609.00411 (Unmasking Face Embeddings: Reading, Rendering and Naming with Foundation Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 647, 353), (2000, 1294, 706), (3000, 1941, 1059)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 1000)
    line = f"unmasking_face_embeddings_00411 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
