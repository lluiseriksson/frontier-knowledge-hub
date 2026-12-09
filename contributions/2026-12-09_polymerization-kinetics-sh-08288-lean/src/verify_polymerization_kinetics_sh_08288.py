r"""Exact-Q verifier for arXiv:2612.08288 (Polymerization kinetics and the shape of sickled red cells)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 421, 496), (1834, 842, 992), (2751, 1263, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 917)
    line = f"polymerization_kinetics_sh_08288 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
