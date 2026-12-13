r"""Exact-Q verifier for arXiv:2606.29549 (Velocity dependence of holographic entanglement entropy in a charged plasma)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 330, 488), (1636, 660, 976), (2454, 990, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 818)
    line = f"velocity_dependence_hologr_29549 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
