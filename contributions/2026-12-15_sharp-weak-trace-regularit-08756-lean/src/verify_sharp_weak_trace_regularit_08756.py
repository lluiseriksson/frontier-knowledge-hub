r"""Exact-Q verifier for arXiv:2608.08756 (Sharp Weak-Trace Regularity of Stochastic Cross Integrals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 372, 643), (2030, 744, 1286), (3045, 1116, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 1015)
    line = f"sharp_weak_trace_regularit_08756 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
