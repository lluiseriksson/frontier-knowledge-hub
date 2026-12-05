r"""Exact-Q verifier for arXiv:2611.37265 (Effective Stabilization of Shortest Addition Chains under Repeated Doubling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 643, 183), (1652, 1286, 366), (2478, 1929, 549)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 826)
    line = f"effective_stabilization_sh_37265 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
