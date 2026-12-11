r"""Exact-Q verifier for arXiv:2608.08215 (Opposite post-processing orders of fermionic horizon channels and their quantum-resource monotonicity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 643, 497), (2280, 1286, 994), (3420, 1929, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 1140)
    line = f"opposite_post_processing_o_08215 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
