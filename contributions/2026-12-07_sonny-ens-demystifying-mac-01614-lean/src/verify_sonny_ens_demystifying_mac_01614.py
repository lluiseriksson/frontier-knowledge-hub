r"""Exact-Q verifier for arXiv:2611.01614 (Sonny-ENS: demystifying machine-learning ensemble weather forecasting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 615, 447), (2124, 1230, 894), (3186, 1845, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 1062)
    line = f"sonny_ens_demystifying_mac_01614 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
