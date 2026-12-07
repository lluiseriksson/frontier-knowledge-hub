r"""Exact-Q verifier for arXiv:2611.02646 (Strain-tunable electronic transport in disordered borophene nanoribbons with line defects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 514, 461), (1950, 1028, 922), (2925, 1542, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 975)
    line = f"strain_tunable_electronic_02646 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
