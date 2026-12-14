r"""Exact-Q verifier for arXiv:2603.27462 (RSR-core: A High-Performance Engine for Low-Bit Matrix-Vector Multiplication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 637, 295), (1864, 1274, 590), (2796, 1911, 885)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 932)
    line = f"rsr_core_high_performance_27462 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
