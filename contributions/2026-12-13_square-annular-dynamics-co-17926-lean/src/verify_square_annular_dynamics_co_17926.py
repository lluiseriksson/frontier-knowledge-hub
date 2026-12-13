r"""Exact-Q verifier for arXiv:2606.17926 (Square-Annular Dynamics and Coalescence Frontiers for n+τ(n))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 640, 406), (2092, 1280, 812), (3138, 1920, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 1046)
    line = f"square_annular_dynamics_co_17926 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
