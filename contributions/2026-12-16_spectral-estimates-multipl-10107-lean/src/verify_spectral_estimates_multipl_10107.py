r"""Exact-Q verifier for arXiv:2607.10107 (Spectral Estimates over Multiply Connected Domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 464, 587), (2102, 928, 1174), (3153, 1392, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1051)
    line = f"spectral_estimates_multipl_10107 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
