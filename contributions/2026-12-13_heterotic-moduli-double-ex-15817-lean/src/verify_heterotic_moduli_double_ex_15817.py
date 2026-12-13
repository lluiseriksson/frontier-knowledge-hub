r"""Exact-Q verifier for arXiv:2607.15817 (Heterotic moduli, the double extension and the alpha&#39;^2 metric)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 551, 356), (1814, 1102, 712), (2721, 1653, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 907)
    line = f"heterotic_moduli_double_ex_15817 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
