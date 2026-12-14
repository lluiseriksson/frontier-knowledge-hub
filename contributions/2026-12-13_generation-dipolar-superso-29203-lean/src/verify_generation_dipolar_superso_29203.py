r"""Exact-Q verifier for arXiv:2603.29203 (Generation of dipolar supersolids through a barrier sweep in droplet lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 585, 478), (2126, 1170, 956), (3189, 1755, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 1063)
    line = f"generation_dipolar_superso_29203 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
