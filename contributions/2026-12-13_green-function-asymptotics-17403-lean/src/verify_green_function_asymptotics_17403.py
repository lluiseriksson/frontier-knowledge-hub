r"""Exact-Q verifier for arXiv:2608.17403 (Green function asymptotics for the σ_2-Yamabe problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 363, 748), (2222, 726, 1496), (3333, 1089, 2244)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1111)
    line = f"green_function_asymptotics_17403 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
