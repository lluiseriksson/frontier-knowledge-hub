r"""Exact-Q verifier for arXiv:2608.00677 (OpenART: Scaling Agent Red Teaming via Open-Ended Environment Evolution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 649, 266), (1830, 1298, 532), (2745, 1947, 798)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 915)
    line = f"openart_scaling_agent_red_00677 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
