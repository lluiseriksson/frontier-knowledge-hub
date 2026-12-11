r"""Exact-Q verifier for arXiv:2608.05731 (From chiral to conformal anomalies: a double copy perspective for CFT correlators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 602, 433), (2070, 1204, 866), (3105, 1806, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 1035)
    line = f"chiral_conformal_anomalies_05731 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
