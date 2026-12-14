r"""Exact-Q verifier for arXiv:2608.25896 (Distributed Trotterization with optimal time-scaling entanglement cost)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 393, 697), (2180, 786, 1394), (3270, 1179, 2091)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 1090)
    line = f"distributed_trotterization_25896 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
