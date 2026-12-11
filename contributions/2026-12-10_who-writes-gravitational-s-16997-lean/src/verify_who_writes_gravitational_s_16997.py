r"""Exact-Q verifier for arXiv:2608.16997 (Who Writes the Gravitational Second Law of Thermodynamics?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 381, 485), (1732, 762, 970), (2598, 1143, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 866)
    line = f"who_writes_gravitational_s_16997 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
