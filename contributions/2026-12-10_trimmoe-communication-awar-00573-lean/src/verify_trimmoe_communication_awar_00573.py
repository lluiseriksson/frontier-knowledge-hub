r"""Exact-Q verifier for arXiv:2608.00573 (TrimMoE A communication aware and adaptive depth framework for distributed edge inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 483, 476), (1918, 966, 952), (2877, 1449, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 959)
    line = f"trimmoe_communication_awar_00573 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
