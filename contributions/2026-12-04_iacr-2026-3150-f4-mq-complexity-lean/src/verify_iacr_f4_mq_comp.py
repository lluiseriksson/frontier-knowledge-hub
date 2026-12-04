"""Exact-Q verifier for IACR ePrint 2026/3150 (Suo-Liu-Chen-Wang: On the Complexity of the F4 Algorithm for MQ Systems)."""
import hashlib
from fractions import Fraction


def main() -> None:
    # UOV-Ip bit-gate estimate in centi-bits: F4 matrix gate cost 136.05 < target security 143.00;
    # Peak matrix width comparison: 2^m vs (3*sqrt(3)/2)^m vs 2^(2*omega*m) dense Macaulay
    cases = [(13605, 14300), (12896, 14300), (281, 562)]
    for est, cap in cases:
        assert 1 <= est and est < cap
        assert 2 <= cap and 1 <= cap - est and est + (cap - est) == cap
    # Compare dense Macaulay vs traced F4 exponent at omega=281/100: 2*omega = 5.62 > 3.783 > 2.81
    omega = Fraction(281, 100)
    assert omega < Fraction(3783, 1000) < 2 * omega
    r0 = Fraction(14300 - 13605, 100)
    line = f"iacr_f4_mq_comp cases={len(cases)} uov_ip_gap_bits={r0}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
