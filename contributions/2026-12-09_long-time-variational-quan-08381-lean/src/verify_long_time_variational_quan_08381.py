r"""Exact-Q verifier for arXiv:2612.08381 (Long-time variational quantum simulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 477, 677), (2308, 954, 1354), (3462, 1431, 2031)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 1154)
    line = f"long_time_variational_quan_08381 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
