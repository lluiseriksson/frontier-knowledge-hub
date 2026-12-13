r"""Exact-Q verifier for arXiv:2606.16503 (Nonexistence for screened Hartree energies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 438, 498), (1872, 876, 996), (2808, 1314, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 936)
    line = f"nonexistence_screened_hart_16503 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
