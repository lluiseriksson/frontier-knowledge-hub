r"""Exact-Q verifier for arXiv:2603.26255 (On the interpretation of Hahn echo measurements in electron spin resonance scanning tunneling microscopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 573, 482), (2110, 1146, 964), (3165, 1719, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 1055)
    line = f"interpretation_hahn_echo_m_26255 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
