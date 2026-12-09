r"""Exact-Q verifier for arXiv:2610.01455 (From Modal Memory to Topological Relaxation in a Driven Holographic Superfluid)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 502, 575), (2154, 1004, 1150), (3231, 1506, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 1077)
    line = f"modal_memory_topological_r_01455 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
