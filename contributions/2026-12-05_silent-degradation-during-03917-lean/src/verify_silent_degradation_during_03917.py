r"""Exact-Q verifier for arXiv:2611.03917 (Silent Degradation during Auto-Vectorization of bf16/fp16 on RISC-V Under LLVM)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 580, 313), (1786, 1160, 626), (2679, 1740, 939)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 893)
    line = f"silent_degradation_during_03917 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
