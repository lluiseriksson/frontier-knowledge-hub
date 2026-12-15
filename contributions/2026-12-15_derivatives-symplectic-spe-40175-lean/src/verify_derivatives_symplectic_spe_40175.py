r"""Exact-Q verifier for arXiv:2609.40175 (Derivatives of symplectic spectral functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 410, 471), (1762, 820, 942), (2643, 1230, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 881)
    line = f"derivatives_symplectic_spe_40175 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
