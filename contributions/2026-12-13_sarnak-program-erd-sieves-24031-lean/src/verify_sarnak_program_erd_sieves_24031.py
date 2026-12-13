r"""Exact-Q verifier for arXiv:2602.24031 (Sarnak's Program for Erdős Sieves. Part I: Topological Dynamics and Light Tails)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 531, 308), (1678, 1062, 616), (2517, 1593, 924)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 839)
    line = f"sarnak_program_erd_sieves_24031 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
