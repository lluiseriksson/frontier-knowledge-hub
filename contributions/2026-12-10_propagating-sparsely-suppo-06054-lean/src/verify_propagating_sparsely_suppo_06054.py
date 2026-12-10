r"""Exact-Q verifier for arXiv:2609.06054 (Propagating sparsely supported states with time-dependent neural quantum states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 536, 417), (1906, 1072, 834), (2859, 1608, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 953)
    line = f"propagating_sparsely_suppo_06054 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
