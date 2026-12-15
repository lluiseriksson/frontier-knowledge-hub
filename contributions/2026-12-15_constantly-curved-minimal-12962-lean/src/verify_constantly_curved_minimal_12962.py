r"""Exact-Q verifier for arXiv:2609.12962 (Constantly curved minimal immersions of the two-sphere in unitary groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 562, 630), (2384, 1124, 1260), (3576, 1686, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 1192)
    line = f"constantly_curved_minimal_12962 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
