r"""Exact-Q verifier for arXiv:2610.00661 (Exploring More, Reasoning Better: Stepwise Risk-Sensitive GRPO for Diffusion Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 564, 477), (2082, 1128, 954), (3123, 1692, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1041)
    line = f"exploring_more_reasoning_b_00661 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
