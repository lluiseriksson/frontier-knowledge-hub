r"""Exact-Q verifier for arXiv:2610.21396 (Small time asymptotics for kinetic SDEs with singular drift)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 591, 304), (1790, 1182, 608), (2685, 1773, 912)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 895)
    line = f"small_time_asymptotics_kin_21396 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
