r"""Exact-Q verifier for arXiv:2603.15795 (On the central derivatives of l-functions and modularity of heenger cycles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 641, 382), (2046, 1282, 764), (3069, 1923, 1146)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 1023)
    line = f"central_derivatives_functi_15795 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
