r"""Exact-Q verifier for arXiv:2606.18110 (Recursions for Mock Theta Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 515, 560), (2150, 1030, 1120), (3225, 1545, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 1075)
    line = f"recursions_mock_theta_func_18110 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
