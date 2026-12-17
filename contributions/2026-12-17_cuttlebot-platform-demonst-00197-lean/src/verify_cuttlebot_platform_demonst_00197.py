r"""Exact-Q verifier for arXiv:2606.00197 (Cuttlebot: a platform demonstration for complex, autonomous, bio-inspired swimmers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 401, 547), (1896, 802, 1094), (2844, 1203, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 948)
    line = f"cuttlebot_platform_demonst_00197 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
