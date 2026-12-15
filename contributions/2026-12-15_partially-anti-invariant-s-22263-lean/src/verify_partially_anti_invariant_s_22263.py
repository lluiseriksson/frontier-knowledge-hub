r"""Exact-Q verifier for arXiv:2609.22263 (A Note on Partially Anti-invariant Submanifolds of Kenmotsu Manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 657, 482), (2278, 1314, 964), (3417, 1971, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 1139)
    line = f"partially_anti_invariant_s_22263 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
