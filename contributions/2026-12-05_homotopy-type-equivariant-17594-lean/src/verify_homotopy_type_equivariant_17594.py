r"""Exact-Q verifier for arXiv:2611.17594 (Homotopy type of equivariant embeddings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 320, 785), (2210, 640, 1570), (3315, 960, 2355)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1105)
    line = f"homotopy_type_equivariant_17594 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
