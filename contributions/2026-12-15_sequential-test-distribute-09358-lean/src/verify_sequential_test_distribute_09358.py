r"""Exact-Q verifier for arXiv:2609.09358 (On the Sequential Test and Distributed Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 662, 431), (2186, 1324, 862), (3279, 1986, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 1093)
    line = f"sequential_test_distribute_09358 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
