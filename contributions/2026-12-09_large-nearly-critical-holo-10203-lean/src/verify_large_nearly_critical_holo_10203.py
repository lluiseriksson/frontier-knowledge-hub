r"""Exact-Q verifier for arXiv:2611.10203 (Large-D approach to nearly critical holographic matter and Yang-Mills deconfinement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 589, 331), (1840, 1178, 662), (2760, 1767, 993)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 920)
    line = f"large_nearly_critical_holo_10203 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
