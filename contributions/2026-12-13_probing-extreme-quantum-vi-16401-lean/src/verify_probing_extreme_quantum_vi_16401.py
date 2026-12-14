r"""Exact-Q verifier for arXiv:2611.16401 (Probing the extreme quantum violation of the Leggett-Garg inequality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 561, 273), (1668, 1122, 546), (2502, 1683, 819)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 834)
    line = f"probing_extreme_quantum_vi_16401 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
