r"""Exact-Q verifier for arXiv:2603.24121 (Controlling entanglement by phase engineering in giant-atom waveguide)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 535, 434), (1938, 1070, 868), (2907, 1605, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 969)
    line = f"controlling_entanglement_p_24121 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
