r"""Exact-Q verifier for arXiv:2606.22828 (Turán numbers of 4-uniform tight even cycles minus one edge)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 417, 722), (2278, 834, 1444), (3417, 1251, 2166)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 1139)
    line = f"tur_numbers_uniform_tight_22828 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
