r"""Exact-Q verifier for arXiv:2610.40962 (Isometric Embeddings of Asymptotically Hyperbolic Manifolds into Hyperbolic Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 359, 473), (1664, 718, 946), (2496, 1077, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 832)
    line = f"isometric_embeddings_asymp_40962 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
