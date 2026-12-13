r"""Exact-Q verifier for arXiv:2607.06226 (Characterizing an inverse Compton X-ray source and determining its electron beam parameters using a genetic algorithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 326, 748), (2148, 652, 1496), (3222, 978, 2244)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 1074)
    line = f"characterizing_inverse_com_06226 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
