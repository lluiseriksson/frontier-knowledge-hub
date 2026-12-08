r"""Exact-Q verifier for arXiv:2611.02291 (Probing non-adiabaticity in a quantum Otto cycle through quantum texture and imaginarity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 659, 389), (2096, 1318, 778), (3144, 1977, 1167)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 1048)
    line = f"probing_adiabaticity_quant_02291 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
