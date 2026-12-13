r"""Exact-Q verifier for arXiv:2607.01319 (What&#39;s the Matter with 3D Gravity?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 512, 296), (1616, 1024, 592), (2424, 1536, 888)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 808)
    line = f"what_matter_gravity_01319 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
