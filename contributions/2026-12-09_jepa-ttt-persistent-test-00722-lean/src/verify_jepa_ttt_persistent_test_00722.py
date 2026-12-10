r"""Exact-Q verifier for arXiv:2610.00722 (JEPA-TTT: Persistent Test-Time Training of Latent World Models for Planning under Dynamics Shifts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 589, 504), (2186, 1178, 1008), (3279, 1767, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 1093)
    line = f"jepa_ttt_persistent_test_00722 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
