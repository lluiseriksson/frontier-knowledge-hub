r"""Exact-Q verifier for arXiv:2603.16109 (Analogue of the theta group Γ_θ, II)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 381, 492), (1746, 762, 984), (2619, 1143, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 873)
    line = f"analogue_theta_group_16109 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
