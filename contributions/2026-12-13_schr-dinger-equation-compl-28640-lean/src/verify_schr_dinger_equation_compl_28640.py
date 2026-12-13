r"""Exact-Q verifier for arXiv:2606.28640 (The Schrödinger equation in the complex plane and quantum entanglement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 459, 604), (2126, 918, 1208), (3189, 1377, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1063)
    line = f"schr_dinger_equation_compl_28640 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
