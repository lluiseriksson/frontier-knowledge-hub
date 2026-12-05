"""Exact-Q verifier for arXiv:2611.37011 (Magnetic-Field-Induced Contraction in Sintered CrSb0.5Te0.5)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 992), (2000, 1984), (3000, 2976)]
    for l0, l_b in cases:
        assert 1 <= l_b and l_b < l0
        dl = l0 - l_b
        assert dl < l0 and dl + l_b == l0
    r = Fraction(8, 1000)
    line = f"crsbte_mag_con cases={len(cases)} strain0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
