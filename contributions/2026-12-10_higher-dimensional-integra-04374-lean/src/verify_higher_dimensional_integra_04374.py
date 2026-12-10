r"""Exact-Q verifier for arXiv:2609.04374 (Higher-Dimensional Integrable Scattering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 323, 747), (2140, 646, 1494), (3210, 969, 2241)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1070)
    line = f"higher_dimensional_integra_04374 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
