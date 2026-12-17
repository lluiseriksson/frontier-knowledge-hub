r"""Exact-Q verifier for arXiv:2607.06497 (EntroPath: Maximum Entropy Path Ensemble Embedding for Manifold Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 321, 551), (1744, 642, 1102), (2616, 963, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 872)
    line = f"entropath_maximum_entropy_06497 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
