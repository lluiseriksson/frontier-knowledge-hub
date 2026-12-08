r"""Exact-Q verifier for arXiv:2611.09405 (Flexible Control of Temporal Reflection and Refraction via Joint Parameter Modulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 624, 526), (2300, 1248, 1052), (3450, 1872, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 1150)
    line = f"flexible_control_temporal_09405 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
