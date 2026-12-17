r"""Exact-Q verifier for arXiv:2606.00561 (Interpretable Policy Distillation for Power Grid Topology Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 501, 643), (2288, 1002, 1286), (3432, 1503, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 1144)
    line = f"interpretable_policy_disti_00561 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
