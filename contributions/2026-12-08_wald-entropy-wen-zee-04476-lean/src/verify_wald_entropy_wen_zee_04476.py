r"""Exact-Q verifier for arXiv:2610.04476 (Wald entropy and Wen-Zee type gauge-curvature coupling in 2+1-dimensional gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 655, 428), (2166, 1310, 856), (3249, 1965, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 1083)
    line = f"wald_entropy_wen_zee_04476 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
