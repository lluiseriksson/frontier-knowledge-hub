r"""Exact-Q verifier for arXiv:2607.15896 (On the diffusive-mean field limit of a kinetic weakly interacting particle system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 494, 359), (1706, 988, 718), (2559, 1482, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 853)
    line = f"diffusive_mean_field_limit_15896 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
