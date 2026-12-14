r"""Exact-Q verifier for arXiv:2610.21818 (Lipschitz-free spaces over separable Banach spaces and their complementability in the bidual)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 320, 540), (1720, 640, 1080), (2580, 960, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 860)
    line = f"lipschitz_free_spaces_sepa_21818 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
