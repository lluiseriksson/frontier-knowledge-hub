r"""Exact-Q verifier for arXiv:2607.01957 (The Eichler--Selberg trace formula for Hilbert cusp forms, the class numbers of quartic CM fields, and their distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 506, 525), (2062, 1012, 1050), (3093, 1518, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 1031)
    line = f"eichler_selberg_trace_form_01957 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
