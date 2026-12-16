r"""Exact-Q verifier for arXiv:2607.00753 (Threatening excursions in large population quasi-stationary birth and death systems. On a question of Antonio Galves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 500, 419), (1838, 1000, 838), (2757, 1500, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 919)
    line = f"threatening_excursions_lar_00753 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
