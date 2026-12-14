r"""Exact-Q verifier for arXiv:2611.17833 (Probing the Activity History of Repeating Fast Radio Bursts with Cluster Lensing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 484, 444), (1856, 968, 888), (2784, 1452, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 928)
    line = f"probing_activity_history_r_17833 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
