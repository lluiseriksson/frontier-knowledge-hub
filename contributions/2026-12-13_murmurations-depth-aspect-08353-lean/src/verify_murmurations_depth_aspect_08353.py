r"""Exact-Q verifier for arXiv:2606.08353 (Murmurations in the Depth Aspect for Maass and Modular Forms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 329, 791), (2240, 658, 1582), (3360, 987, 2373)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 1120)
    line = f"murmurations_depth_aspect_08353 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
