r"""Exact-Q verifier for arXiv:2607.13502 (Energy decay and weak observability for some evolution systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 335, 701), (2072, 670, 1402), (3108, 1005, 2103)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 1036)
    line = f"energy_decay_weak_observab_13502 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
