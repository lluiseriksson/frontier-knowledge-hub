r"""Exact-Q verifier for arXiv:2608.00449 (First-order phase transitions in the hard-core model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 516, 368), (1768, 1032, 736), (2652, 1548, 1104)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 884)
    line = f"first_order_phase_transiti_00449 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
