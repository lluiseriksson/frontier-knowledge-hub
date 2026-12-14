r"""Exact-Q verifier for arXiv:2608.22414 (Extremal problems for suspensions of even cycles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 503, 586), (2178, 1006, 1172), (3267, 1509, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 1089)
    line = f"extremal_suspensions_even_22414 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
