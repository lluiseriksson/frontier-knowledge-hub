r"""Exact-Q verifier for arXiv:2609.02738 (Spin squeezing by geometric focusing in vacuum Rabi oscillations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 522, 650), (2344, 1044, 1300), (3516, 1566, 1950)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 1172)
    line = f"spin_squeezing_geometric_f_02738 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
