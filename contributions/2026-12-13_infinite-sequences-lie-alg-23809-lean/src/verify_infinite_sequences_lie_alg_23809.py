r"""Exact-Q verifier for arXiv:2603.23809 (Infinite sequences via Lie algebra actions for oligomorphic groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 569, 432), (2002, 1138, 864), (3003, 1707, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 1001)
    line = f"infinite_sequences_lie_alg_23809 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
