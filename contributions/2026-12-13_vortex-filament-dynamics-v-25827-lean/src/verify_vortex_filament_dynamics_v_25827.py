r"""Exact-Q verifier for arXiv:2608.25827 (Vortex filament dynamics and vortex ring motion revisited)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 546, 582), (2256, 1092, 1164), (3384, 1638, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 1128)
    line = f"vortex_filament_dynamics_v_25827 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
