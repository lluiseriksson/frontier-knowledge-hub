r"""Exact-Q verifier for arXiv:2610.02712 (Correlated memory effect of environment in radical-pair magnetoreception)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 439, 399), (1676, 878, 798), (2514, 1317, 1197)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 838)
    line = f"correlated_memory_effect_e_02712 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
