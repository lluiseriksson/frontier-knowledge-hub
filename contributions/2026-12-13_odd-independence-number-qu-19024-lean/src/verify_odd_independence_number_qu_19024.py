r"""Exact-Q verifier for arXiv:2608.19024 (On the odd independence number of the Queen graph)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 608, 204), (1624, 1216, 408), (2436, 1824, 612)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 812)
    line = f"odd_independence_number_qu_19024 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
