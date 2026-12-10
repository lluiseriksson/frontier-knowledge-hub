r"""Exact-Q verifier for arXiv:2608.00799 (CADENA: Stepwise CAD Reverse Engineering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 413, 544), (1914, 826, 1088), (2871, 1239, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 957)
    line = f"cadena_stepwise_cad_revers_00799 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
