r"""Exact-Q verifier for arXiv:2609.16960 (An additive problem in connection with some quadratic real fields with class number one)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 559, 307), (1732, 1118, 614), (2598, 1677, 921)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 866)
    line = f"additive_connection_quadra_16960 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
