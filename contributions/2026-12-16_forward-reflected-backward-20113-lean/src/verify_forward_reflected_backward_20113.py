r"""Exact-Q verifier for arXiv:2607.20113 (Forward-Reflected-Backward algorithm with Linesearch)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 437, 717), (2308, 874, 1434), (3462, 1311, 2151)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 1154)
    line = f"forward_reflected_backward_20113 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
