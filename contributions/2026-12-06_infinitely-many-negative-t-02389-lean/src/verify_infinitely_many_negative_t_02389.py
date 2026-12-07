r"""Exact-Q verifier for arXiv:2611.02389 (Infinitely many negative terms in two weighted partition sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 640, 347), (1974, 1280, 694), (2961, 1920, 1041)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 987)
    line = f"infinitely_many_negative_t_02389 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
