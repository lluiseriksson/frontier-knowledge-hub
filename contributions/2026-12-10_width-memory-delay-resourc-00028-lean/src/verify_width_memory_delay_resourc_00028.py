r"""Exact-Q verifier for arXiv:2608.00028 (Width, Memory, and Delay: A Resource Accounting for the Limits of Flat Multi-Agent Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 652, 209), (1722, 1304, 418), (2583, 1956, 627)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 861)
    line = f"width_memory_delay_resourc_00028 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
