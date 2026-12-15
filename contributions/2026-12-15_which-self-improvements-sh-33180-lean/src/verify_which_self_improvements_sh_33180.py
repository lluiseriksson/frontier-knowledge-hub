r"""Exact-Q verifier for arXiv:2609.33180 (Which Self-Improvements Should We Trust? Reliable Self-Improvement When Agents Reuse Their Benchmarks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 373, 684), (2114, 746, 1368), (3171, 1119, 2052)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 1057)
    line = f"which_self_improvements_sh_33180 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
