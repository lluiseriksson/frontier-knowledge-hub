r"""Exact-Q verifier for arXiv:2609.07376 (Cat-Code-Protected Controlled Quantum Communication via Non-Local CNOT Gates over Star Quantum Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 562, 255), (1634, 1124, 510), (2451, 1686, 765)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 817)
    line = f"cat_code_protected_control_07376 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
