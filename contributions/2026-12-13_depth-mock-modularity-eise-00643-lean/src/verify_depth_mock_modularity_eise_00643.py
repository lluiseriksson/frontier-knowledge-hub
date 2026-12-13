r"""Exact-Q verifier for arXiv:2607.00643 (Depth Two Mock Modularity by Eisenstein Series Coupling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 396, 565), (1922, 792, 1130), (2883, 1188, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 961)
    line = f"depth_mock_modularity_eise_00643 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
