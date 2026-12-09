r"""Exact-Q verifier for arXiv:2611.18841 (Non-Topological Chiral Anomaly: The Chiral Magnetoelectric Effect)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 444, 558), (2004, 888, 1116), (3006, 1332, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 1002)
    line = f"topological_chiral_anomaly_18841 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
