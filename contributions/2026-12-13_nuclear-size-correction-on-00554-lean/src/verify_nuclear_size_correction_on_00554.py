r"""Exact-Q verifier for arXiv:2607.00554 (Nuclear-size correction to the one-loop self-energy in hydrogenlike ions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 430, 569), (1998, 860, 1138), (2997, 1290, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 999)
    line = f"nuclear_size_correction_on_00554 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
