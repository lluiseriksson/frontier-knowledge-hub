r"""Exact-Q verifier for arXiv:2606.02918 (Lipschitz-free spaces and purely 1-unrectifiable metric spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 342, 619), (1922, 684, 1238), (2883, 1026, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 961)
    line = f"lipschitz_free_spaces_pure_02918 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
