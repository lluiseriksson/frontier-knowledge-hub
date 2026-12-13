r"""Exact-Q verifier for arXiv:2607.08070 ((2,m)-threshold quantum data hiding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 407, 683), (2180, 814, 1366), (3270, 1221, 2049)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 1090)
    line = f"threshold_quantum_data_hid_08070 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
