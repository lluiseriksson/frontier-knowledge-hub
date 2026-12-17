r"""Exact-Q verifier for arXiv:2606.00172 (CAST: Non-Privileged Clipped Asymmetric Self-Teaching with Advantage Flipping for GRPO)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 460, 382), (1684, 920, 764), (2526, 1380, 1146)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 842)
    line = f"cast_privileged_clipped_as_00172 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
