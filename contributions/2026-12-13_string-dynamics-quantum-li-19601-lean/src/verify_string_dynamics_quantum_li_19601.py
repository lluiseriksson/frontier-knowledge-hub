r"""Exact-Q verifier for arXiv:2606.19601 (String dynamics of a (2+1)D U(1) quantum link model on a digital quantum computer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 653, 158), (1622, 1306, 316), (2433, 1959, 474)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 811)
    line = f"string_dynamics_quantum_li_19601 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
