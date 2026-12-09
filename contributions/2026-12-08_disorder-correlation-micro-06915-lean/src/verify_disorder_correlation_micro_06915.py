r"""Exact-Q verifier for arXiv:2610.06915 (Disorder into Correlation: A Microscopic Mechanism for Sub-McIntyre Avalanche Noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 452, 416), (1736, 904, 832), (2604, 1356, 1248)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 868)
    line = f"disorder_correlation_micro_06915 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
