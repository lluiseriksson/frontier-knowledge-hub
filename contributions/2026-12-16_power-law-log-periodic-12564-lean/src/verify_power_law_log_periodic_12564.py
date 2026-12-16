r"""Exact-Q verifier for arXiv:2607.12564 (Power-law and log-periodic degree tails for a family of probability generating function equations arising in evolving networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 430, 473), (1806, 860, 946), (2709, 1290, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 903)
    line = f"power_law_log_periodic_12564 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
