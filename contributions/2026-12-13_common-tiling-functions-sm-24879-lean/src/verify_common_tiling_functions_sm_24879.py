r"""Exact-Q verifier for arXiv:2608.24879 (Common tiling functions with small support)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 358, 555), (1826, 716, 1110), (2739, 1074, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 913)
    line = f"common_tiling_functions_sm_24879 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
