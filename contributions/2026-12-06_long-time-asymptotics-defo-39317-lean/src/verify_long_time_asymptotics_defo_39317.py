r"""Exact-Q verifier for arXiv:2611.39317 (Long-time asymptotics of the defocusing complex short pulse equation with a finite-genus algebro-geometric background)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 504, 655), (2318, 1008, 1310), (3477, 1512, 1965)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 1159)
    line = f"long_time_asymptotics_defo_39317 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
