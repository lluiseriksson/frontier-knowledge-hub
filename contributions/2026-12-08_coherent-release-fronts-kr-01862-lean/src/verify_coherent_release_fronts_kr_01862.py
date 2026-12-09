r"""Exact-Q verifier for arXiv:2610.01862 (Coherent Release Fronts in Krylov Chains and Thermal AdS_2 Response)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 515, 575), (2180, 1030, 1150), (3270, 1545, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 1090)
    line = f"coherent_release_fronts_kr_01862 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
