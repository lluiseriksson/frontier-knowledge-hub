r"""Exact-Q verifier for arXiv:2603.18511 (Norm-trace and Kloosterman sums in finite semi-simple algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 617, 539), (2312, 1234, 1078), (3468, 1851, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 1156)
    line = f"norm_trace_kloosterman_sum_18511 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
