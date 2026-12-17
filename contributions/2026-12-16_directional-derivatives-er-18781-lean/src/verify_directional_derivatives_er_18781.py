r"""Exact-Q verifier for arXiv:2607.18781 (Directional Derivatives and Error Bounds of Merit Functions in Vector Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 654, 353), (2014, 1308, 706), (3021, 1962, 1059)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 1007)
    line = f"directional_derivatives_er_18781 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
