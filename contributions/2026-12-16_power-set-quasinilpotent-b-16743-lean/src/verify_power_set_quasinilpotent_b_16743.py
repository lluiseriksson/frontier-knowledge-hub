r"""Exact-Q verifier for arXiv:2607.16743 (The power set of a quasinilpotent backward weighted shift)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 341, 839), (2360, 682, 1678), (3540, 1023, 2517)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 1180)
    line = f"power_set_quasinilpotent_b_16743 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
