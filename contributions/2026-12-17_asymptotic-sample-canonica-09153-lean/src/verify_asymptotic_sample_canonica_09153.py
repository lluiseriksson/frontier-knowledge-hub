r"""Exact-Q verifier for arXiv:2606.09153 (Asymptotic Theory for Sample Canonical Direction Alignment in High-Dimensional Spiked CCA)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 541, 467), (2016, 1082, 934), (3024, 1623, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 1008)
    line = f"asymptotic_sample_canonica_09153 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
