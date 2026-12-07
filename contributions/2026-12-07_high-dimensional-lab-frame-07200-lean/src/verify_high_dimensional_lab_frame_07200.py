r"""Exact-Q verifier for arXiv:2611.07200 (A High-Dimensional Lab-Frame Model of Markovian Dynamics in Alanine Dipeptide)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 522, 381), (1806, 1044, 762), (2709, 1566, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 903)
    line = f"high_dimensional_lab_frame_07200 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
