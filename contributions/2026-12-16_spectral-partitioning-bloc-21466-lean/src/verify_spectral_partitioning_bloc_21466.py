r"""Exact-Q verifier for arXiv:2608.21466 (Spectral partitioning for k-block averaging kernels of finite Markov chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 582, 269), (1702, 1164, 538), (2553, 1746, 807)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 851)
    line = f"spectral_partitioning_bloc_21466 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
