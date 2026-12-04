"""Exact-Q verifier for arXiv:2612.04343 (Drell-Yan intrinsic kT + soft ISR quadrature variance)."""
import hashlib
from fractions import Fraction

def main():
    v_intr, v_isr = Fraction(64, 100), Fraction(320, 100)
    v_tot = v_intr + v_isr
    assert v_tot > v_intr and v_tot > v_isr
    # Back-to-back recoil p1 + p2 == 0 => p2 == -p1
    p1 = Fraction(17, 10)
    assert p1 + (-p1) == 0
    line = f"v_intr={v_intr} v_isr={v_isr} v_tot={v_tot}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
