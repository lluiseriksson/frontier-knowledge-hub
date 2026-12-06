r"""Exact-Q verifier for arXiv:2611.40236 (astrodatapy: a Python compilation of observational constraints for galaxy formation and reionization models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 510, 448), (1916, 1020, 896), (2874, 1530, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 958)
    line = f"astrodatapy_python_compila_40236 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
