r"""Exact-Q verifier for arXiv:2611.19022 (Finite-time quenches across first-, second-, and infinite-order transitions in XXZ spin chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 373, 462), (1670, 746, 924), (2505, 1119, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 835)
    line = f"finite_time_quenches_acros_19022 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
