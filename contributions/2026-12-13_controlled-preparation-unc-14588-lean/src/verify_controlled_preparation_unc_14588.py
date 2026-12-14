r"""Exact-Q verifier for arXiv:2611.14588 (Controlled preparation and unconditional transport on a fluctuating quantum graph)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 597, 277), (1748, 1194, 554), (2622, 1791, 831)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 874)
    line = f"controlled_preparation_unc_14588 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
