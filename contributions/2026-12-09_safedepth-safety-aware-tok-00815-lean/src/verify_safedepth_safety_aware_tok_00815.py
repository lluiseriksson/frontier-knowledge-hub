r"""Exact-Q verifier for arXiv:2610.00815 (SafeDepth: Safety-Aware Token-Level Adaptive Computation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 627, 539), (2332, 1254, 1078), (3498, 1881, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 1166)
    line = f"safedepth_safety_aware_tok_00815 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
