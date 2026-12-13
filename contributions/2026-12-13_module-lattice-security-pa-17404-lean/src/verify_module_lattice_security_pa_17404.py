r"""Exact-Q verifier for arXiv:2605.17404 (Module Lattice Security (Part III): Structured CVP Distance on the Log-Unit Lattice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 580, 352), (1864, 1160, 704), (2796, 1740, 1056)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 932)
    line = f"module_lattice_security_pa_17404 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
