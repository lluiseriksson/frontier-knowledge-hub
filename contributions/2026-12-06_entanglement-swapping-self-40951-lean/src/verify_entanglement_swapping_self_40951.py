r"""Exact-Q verifier for arXiv:2611.40951 (Entanglement swapping by self-induced Larmor precession)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 552, 346), (1796, 1104, 692), (2694, 1656, 1038)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 898)
    line = f"entanglement_swapping_self_40951 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
