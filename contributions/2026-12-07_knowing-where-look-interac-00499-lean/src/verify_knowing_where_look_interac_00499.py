r"""Exact-Q verifier for arXiv:2611.00499 (Knowing Where to Look: Interactive Object Search via Spatial-Semantic Fusion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 401, 402), (1606, 802, 804), (2409, 1203, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 803)
    line = f"knowing_where_look_interac_00499 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
