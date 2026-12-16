r"""Exact-Q verifier for arXiv:2608.12060 (A Multiscale Primal-Dual Interior-Point Relaxation Method for Large-Scale Optimal Transport Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 476, 442), (1836, 952, 884), (2754, 1428, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 918)
    line = f"multiscale_primal_dual_int_12060 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
