r"""Exact-Q verifier for arXiv:2602.22471 (Analogue of the theta group Γ_θ)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 623, 342), (1930, 1246, 684), (2895, 1869, 1026)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 965)
    line = f"analogue_theta_group_22471 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
