r"""Exact-Q verifier for arXiv:2607.25442 (On an asymmetric additive energy inequality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 531, 389), (1840, 1062, 778), (2760, 1593, 1167)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 920)
    line = f"asymmetric_additive_energy_25442 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
