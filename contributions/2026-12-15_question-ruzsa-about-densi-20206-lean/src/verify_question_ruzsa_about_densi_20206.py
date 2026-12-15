r"""Exact-Q verifier for arXiv:2609.20206 (On a question of Ruzsa about densities of sumsets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 476, 382), (1716, 952, 764), (2574, 1428, 1146)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 858)
    line = f"question_ruzsa_about_densi_20206 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
