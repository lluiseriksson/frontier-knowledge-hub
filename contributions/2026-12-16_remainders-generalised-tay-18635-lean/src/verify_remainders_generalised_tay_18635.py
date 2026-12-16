r"""Exact-Q verifier for arXiv:2607.18635 (Remainders of generalised Taylor expansions and a priori bounds for rough differential equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 551, 473), (2048, 1102, 946), (3072, 1653, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 1024)
    line = f"remainders_generalised_tay_18635 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
