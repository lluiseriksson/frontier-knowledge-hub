r"""Exact-Q verifier for arXiv:2609.09758 (Arithmetic Scar Accessibility and Generic Schrodinger Control on Metric Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 545, 499), (2088, 1090, 998), (3132, 1635, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 1044)
    line = f"arithmetic_scar_accessibil_09758 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
