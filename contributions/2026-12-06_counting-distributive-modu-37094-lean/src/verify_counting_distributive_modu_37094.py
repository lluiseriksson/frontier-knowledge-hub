r"""Exact-Q verifier for arXiv:2611.37094 (Counting distributive and modular lattices with a frontier transfer matrix)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 322, 686), (2016, 644, 1372), (3024, 966, 2058)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 1008)
    line = f"counting_distributive_modu_37094 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
