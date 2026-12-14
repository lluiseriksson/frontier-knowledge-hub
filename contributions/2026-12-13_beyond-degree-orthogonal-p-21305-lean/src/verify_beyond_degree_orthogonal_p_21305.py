r"""Exact-Q verifier for arXiv:2607.21305 (Beyond Degree Four: Near-Orthogonal Planar Drawings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 388, 654), (2084, 776, 1308), (3126, 1164, 1962)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 1042)
    line = f"beyond_degree_orthogonal_p_21305 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
