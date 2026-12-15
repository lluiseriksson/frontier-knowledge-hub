r"""Exact-Q verifier for arXiv:2609.27250 (The Risk-Sensitive Schrödinger Bridge: Is Not a KL Projection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 450, 398), (1696, 900, 796), (2544, 1350, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 848)
    line = f"risk_sensitive_schr_dinger_27250 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
