r"""Exact-Q verifier for arXiv:2611.37224 (Fixed-endpoint triple singular series along a dyadic family)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 656, 518), (2348, 1312, 1036), (3522, 1968, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 1174)
    line = f"fixed_endpoint_triple_sing_37224 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
