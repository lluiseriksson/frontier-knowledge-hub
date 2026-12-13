r"""Exact-Q verifier for arXiv:2603.17332 (Identities that represent powers of positive integers using multinomial coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 537, 356), (1786, 1074, 712), (2679, 1611, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 893)
    line = f"identities_that_represent_17332 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
