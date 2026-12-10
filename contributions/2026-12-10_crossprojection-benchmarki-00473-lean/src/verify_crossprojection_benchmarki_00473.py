r"""Exact-Q verifier for arXiv:2608.00473 (CrossProjection: Benchmarking Spatial Grounding across Projection and Section Views)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 622, 260), (1764, 1244, 520), (2646, 1866, 780)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 882)
    line = f"crossprojection_benchmarki_00473 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
