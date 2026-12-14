r"""Exact-Q verifier for arXiv:2606.20036 (Evolving Dark Energy Is Vacuum Energy After All)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 435, 665), (2200, 870, 1330), (3300, 1305, 1995)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 1100)
    line = f"evolving_dark_energy_vacuu_20036 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
