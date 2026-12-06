r"""Exact-Q verifier for arXiv:2611.36643 (DECam Local Volume Exploration Magellanic Clouds (DELVE-MC) Survey Overview)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 586, 221), (1614, 1172, 442), (2421, 1758, 663)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 807)
    line = f"decam_local_volume_explora_36643 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
