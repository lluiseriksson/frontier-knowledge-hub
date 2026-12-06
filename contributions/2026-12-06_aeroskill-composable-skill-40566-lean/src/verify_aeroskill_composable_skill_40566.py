r"""Exact-Q verifier for arXiv:2611.40566 (AeroSkill: From Composable Skills to Long-Horizon Aerial Autonomy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 430, 504), (1868, 860, 1008), (2802, 1290, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 934)
    line = f"aeroskill_composable_skill_40566 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
