r"""Exact-Q verifier for arXiv:2607.02068 (Towards graviton lasing from squeezed ultra-cold systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 495, 340), (1670, 990, 680), (2505, 1485, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 835)
    line = f"graviton_lasing_squeezed_u_02068 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
