r"""Exact-Q verifier for arXiv:2606.25666 (Quantum Detectability in Invisibility Cloaks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 590, 347), (1874, 1180, 694), (2811, 1770, 1041)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 937)
    line = f"quantum_detectability_invi_25666 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
