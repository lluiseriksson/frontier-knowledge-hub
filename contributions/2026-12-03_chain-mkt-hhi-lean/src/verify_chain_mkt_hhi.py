"""Exact-Q verifier for arXiv:2612.03030 (Blockchain data marketplace HHI concentration bounds)."""
import hashlib
from fractions import Fraction

def main():
    # Equal 3-way decentralized vs concentrated (85%, 10%, 5%) vs monopoly (100%, 0%, 0%)
    for shares in [
        (Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)),
        (Fraction(85, 100), Fraction(10, 100), Fraction(5, 100)),
        (Fraction(1, 1), Fraction(0, 1), Fraction(0, 1)),
    ]:
        hhi = sum(s * s for s in shares)
        assert Fraction(1, 3) <= hhi <= Fraction(1, 1)
    hhi_conc = Fraction(85, 100)**2 + Fraction(10, 100)**2 + Fraction(5, 100)**2
    line = f"HHI_min=1/3 HHI_conc={hhi_conc} HHI_max=1"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
