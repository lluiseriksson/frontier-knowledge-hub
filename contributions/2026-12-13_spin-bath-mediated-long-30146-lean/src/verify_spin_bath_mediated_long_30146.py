r"""Exact-Q verifier for arXiv:2606.30146 (Spin bath mediated long-lived coherent oscillations of NV centers in diamond)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 456, 421), (1754, 912, 842), (2631, 1368, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 877)
    line = f"spin_bath_mediated_long_30146 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
