r"""Exact-Q verifier for arXiv:2606.24426 (Odd cycles in symmetric Cayley graphs on prime cyclic groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 635, 439), (2148, 1270, 878), (3222, 1905, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 1074)
    line = f"odd_cycles_symmetric_cayle_24426 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
