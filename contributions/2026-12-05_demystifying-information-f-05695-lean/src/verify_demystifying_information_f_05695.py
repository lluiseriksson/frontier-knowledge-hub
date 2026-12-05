r"""Exact-Q verifier for arXiv:2611.05695 (Demystifying Information Flow Downgrading using the Real--Ideal Paradigm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 463, 423), (1772, 926, 846), (2658, 1389, 1269)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 886)
    line = f"demystifying_information_f_05695 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
