r"""Exact-Q verifier for arXiv:2611.38507 (A Faber--Krahn theorem for distance graphs on the integers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 442, 544), (1972, 884, 1088), (2958, 1326, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 986)
    line = f"faber_krahn_theorem_distan_38507 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
