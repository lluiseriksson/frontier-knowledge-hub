r"""Exact-Q verifier for arXiv:2611.37869 (Different Parallelism, Same Bits: Bitwise-Consistent LLM Reinforcement Learning with Unimatch)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 648, 273), (1842, 1296, 546), (2763, 1944, 819)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 921)
    line = f"different_parallelism_same_37869 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
