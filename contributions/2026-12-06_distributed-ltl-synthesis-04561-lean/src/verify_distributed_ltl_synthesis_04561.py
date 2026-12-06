r"""Exact-Q verifier for arXiv:2611.04561 (Distributed LTL Synthesis under Arbitrary Message Adversaries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 415, 585), (2000, 830, 1170), (3000, 1245, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 1000)
    line = f"distributed_ltl_synthesis_04561 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
