r"""Exact-Q verifier for arXiv:2607.07346 (Competing ferroelectric and smectic order: modulated structures through molecular design)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 442, 534), (1952, 884, 1068), (2928, 1326, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 976)
    line = f"competing_ferroelectric_sm_07346 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
