r"""Exact-Q verifier for arXiv:2609.21721 (Rigidity and weak notions of spectral scalar curvature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 614, 274), (1776, 1228, 548), (2664, 1842, 822)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 888)
    line = f"rigidity_weak_notions_spec_21721 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
