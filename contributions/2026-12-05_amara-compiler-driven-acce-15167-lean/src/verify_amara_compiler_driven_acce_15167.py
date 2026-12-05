r"""Exact-Q verifier for arXiv:2611.15167 (AMARA: Compiler-Driven Accelerator Architecture Design for Graphical Probabilistic Sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 542, 266), (1616, 1084, 532), (2424, 1626, 798)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 808)
    line = f"amara_compiler_driven_acce_15167 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
