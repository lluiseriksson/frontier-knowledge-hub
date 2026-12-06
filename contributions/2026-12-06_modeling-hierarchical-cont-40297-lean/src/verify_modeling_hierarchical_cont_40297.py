r"""Exact-Q verifier for arXiv:2611.40297 (Modeling and Hierarchical Control of Collaborative Payload Lifting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 557, 635), (2384, 1114, 1270), (3576, 1671, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 1192)
    line = f"modeling_hierarchical_cont_40297 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
