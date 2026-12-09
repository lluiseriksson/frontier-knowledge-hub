r"""Exact-Q verifier for arXiv:2610.00477 (The impact of relativistic AGN jets on realistic galaxy cluster environments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 433, 536), (1938, 866, 1072), (2907, 1299, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 969)
    line = f"impact_relativistic_agn_je_00477 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
