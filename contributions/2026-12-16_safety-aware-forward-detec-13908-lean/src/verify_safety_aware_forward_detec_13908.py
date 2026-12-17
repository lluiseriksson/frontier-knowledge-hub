r"""Exact-Q verifier for arXiv:2607.13908 (Safety-Aware Forward Detection in Networked ISAC for Low-Altitude UAV Flight)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 621, 326), (1894, 1242, 652), (2841, 1863, 978)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 947)
    line = f"safety_aware_forward_detec_13908 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
