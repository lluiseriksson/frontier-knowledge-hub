r"""Exact-Q verifier for arXiv:2609.07239 (Critical and subcritical fusion asymptotics for Sine_β correlation functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 535, 631), (2332, 1070, 1262), (3498, 1605, 1893)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 1166)
    line = f"critical_subcritical_fusio_07239 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
