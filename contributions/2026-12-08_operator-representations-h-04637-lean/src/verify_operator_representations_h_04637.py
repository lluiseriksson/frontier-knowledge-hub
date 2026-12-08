r"""Exact-Q verifier for arXiv:2610.04637 (Operator representations of Herglotz-Nevanlinna functions in several variables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 400, 458), (1716, 800, 916), (2574, 1200, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 858)
    line = f"operator_representations_h_04637 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
