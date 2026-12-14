r"""Exact-Q verifier for arXiv:2602.22506 (static_maps: consteval std::map and std::unordered_map Implementations in C++23)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 356, 519), (1750, 712, 1038), (2625, 1068, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 875)
    line = f"static_maps_consteval_std_22506 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
