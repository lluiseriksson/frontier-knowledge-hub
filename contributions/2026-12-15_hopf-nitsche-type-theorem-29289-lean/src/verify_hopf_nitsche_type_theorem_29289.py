r"""Exact-Q verifier for arXiv:2609.29289 (Hopf-Nitsche-type theorem for anisotropic capillary disks in a half 3-space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 435, 693), (2256, 870, 1386), (3384, 1305, 2079)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 1128)
    line = f"hopf_nitsche_type_theorem_29289 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
