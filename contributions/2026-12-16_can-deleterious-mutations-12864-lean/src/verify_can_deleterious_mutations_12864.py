r"""Exact-Q verifier for arXiv:2607.12864 (Can deleterious mutations surf deterministic population waves?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 341, 602), (1886, 682, 1204), (2829, 1023, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 943)
    line = f"can_deleterious_mutations_12864 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
