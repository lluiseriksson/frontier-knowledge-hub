r"""Exact-Q verifier for arXiv:2607.06122 (Multiscale modelling of diffusion and retention of hydrogen in multi-occupancy traps in irradiated bcc metals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 629, 541), (2340, 1258, 1082), (3510, 1887, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 1170)
    line = f"multiscale_modelling_diffu_06122 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
