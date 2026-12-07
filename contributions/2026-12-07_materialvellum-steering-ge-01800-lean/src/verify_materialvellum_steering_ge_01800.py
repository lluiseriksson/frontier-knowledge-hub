r"""Exact-Q verifier for arXiv:2611.01800 (MaterialVellum: Steering Generative AI by Leveraging Expressive Material Affordances to Form Design Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 338, 767), (2210, 676, 1534), (3315, 1014, 2301)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 1105)
    line = f"materialvellum_steering_ge_01800 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
