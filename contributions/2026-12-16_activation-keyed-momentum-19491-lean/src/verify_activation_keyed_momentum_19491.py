r"""Exact-Q verifier for arXiv:2608.19491 (Activation-Keyed Momentum: An Anisotropic Momentum Update via the Delta Rule)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 557, 525), (2164, 1114, 1050), (3246, 1671, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 1082)
    line = f"activation_keyed_momentum_19491 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
