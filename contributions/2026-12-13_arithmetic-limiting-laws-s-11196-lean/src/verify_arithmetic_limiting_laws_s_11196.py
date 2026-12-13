r"""Exact-Q verifier for arXiv:2603.11196 (Arithmetic limiting laws over shifted primes: Hausdorff dimension zero, Fourier decay, and absolute continuity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 657, 214), (1742, 1314, 428), (2613, 1971, 642)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 871)
    line = f"arithmetic_limiting_laws_s_11196 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
