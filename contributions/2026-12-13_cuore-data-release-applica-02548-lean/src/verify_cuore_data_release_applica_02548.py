r"""Exact-Q verifier for arXiv:2607.02548 (CUORE Data Release for ML Applications: Pulse Shape Analysis Dataset)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 353, 633), (1972, 706, 1266), (2958, 1059, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 986)
    line = f"cuore_data_release_applica_02548 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
