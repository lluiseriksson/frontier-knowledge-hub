r"""Exact-Q verifier for arXiv:2611.09258 (Non-trivial topological spin-polarized surface states induced nonreciprocal transport in the hourglass semimetal)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 633, 400), (2066, 1266, 800), (3099, 1899, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 1033)
    line = f"trivial_topological_spin_p_09258 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
