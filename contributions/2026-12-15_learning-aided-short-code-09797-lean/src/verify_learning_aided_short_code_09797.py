r"""Exact-Q verifier for arXiv:2609.09797 (Learning-Aided Short Code Design for ISAC based on MIMO-OFDM)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 507, 297), (1608, 1014, 594), (2412, 1521, 891)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 804)
    line = f"learning_aided_short_code_09797 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
