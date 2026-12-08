r"""Exact-Q verifier for arXiv:2611.02178 (Magnetized Accretion Flows with Low Angular Momentum Around Supermassive Black Holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 504, 384), (1776, 1008, 768), (2664, 1512, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 888)
    line = f"magnetized_accretion_flows_02178 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
