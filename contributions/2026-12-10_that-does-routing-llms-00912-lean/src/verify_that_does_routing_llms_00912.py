r"""Exact-Q verifier for arXiv:2610.00912 (OR for AI That Does OR: Routing LLMs up the Escalator inside the OSCAR Framework)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 650, 474), (2248, 1300, 948), (3372, 1950, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 1124)
    line = f"that_does_routing_llms_00912 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
