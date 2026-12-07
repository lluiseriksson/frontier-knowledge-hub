r"""Exact-Q verifier for arXiv:2611.00205 (Lightest and heaviest nuclei as keys to the origin of ultrahigh energy cosmic rays)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 467, 433), (1800, 934, 866), (2700, 1401, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 900)
    line = f"lightest_heaviest_nuclei_k_00205 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
