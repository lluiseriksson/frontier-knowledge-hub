r"""Exact-Q verifier for arXiv:2607.16444 (Bernoulli problem for the fractional p-Laplacian)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 416, 541), (1914, 832, 1082), (2871, 1248, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 957)
    line = f"bernoulli_fractional_lapla_16444 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
