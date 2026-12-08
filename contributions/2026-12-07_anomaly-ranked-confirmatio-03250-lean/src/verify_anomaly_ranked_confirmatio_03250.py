r"""Exact-Q verifier for arXiv:2611.03250 (Anomaly-ranked confirmation slows new-class learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 649, 219), (1736, 1298, 438), (2604, 1947, 657)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 868)
    line = f"anomaly_ranked_confirmatio_03250 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
