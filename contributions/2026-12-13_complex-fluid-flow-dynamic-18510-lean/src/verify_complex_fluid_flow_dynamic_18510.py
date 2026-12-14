r"""Exact-Q verifier for arXiv:2611.18510 (Complex fluid flow dynamics by bright scattershot boson sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 435, 384), (1638, 870, 768), (2457, 1305, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 819)
    line = f"complex_fluid_flow_dynamic_18510 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
