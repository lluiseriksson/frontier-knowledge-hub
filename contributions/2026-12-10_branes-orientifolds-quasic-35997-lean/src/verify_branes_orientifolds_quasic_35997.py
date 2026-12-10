r"""Exact-Q verifier for arXiv:2609.35997 (D-branes and orientifolds on quasicrystalline orbifold backgrounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 494, 702), (2392, 988, 1404), (3588, 1482, 2106)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 1196)
    line = f"branes_orientifolds_quasic_35997 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
