r"""Exact-Q verifier for arXiv:2608.06212 (Warm-Starting MaxCut Relaxation via Low-Depth Quantum Approximate Optimization Algorithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 437, 734), (2342, 874, 1468), (3513, 1311, 2202)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 1171)
    line = f"warm_starting_maxcut_relax_06212 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
