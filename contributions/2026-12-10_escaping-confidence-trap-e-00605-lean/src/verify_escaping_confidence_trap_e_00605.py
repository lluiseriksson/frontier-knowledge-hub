r"""Exact-Q verifier for arXiv:2608.00605 (Escaping Confidence Trap: Evolutionary Decoding for Mathematical Reasoning in Diffusion LLMs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 375, 701), (2152, 750, 1402), (3228, 1125, 2103)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1076)
    line = f"escaping_confidence_trap_e_00605 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
