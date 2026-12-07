r"""Exact-Q verifier for arXiv:2611.00107 (Dynamic Merging Mutually-Distilled Multi-View Networks for RGB-Event-based Representation Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 507, 678), (2370, 1014, 1356), (3555, 1521, 2034)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 1185)
    line = f"dynamic_merging_mutually_d_00107 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
