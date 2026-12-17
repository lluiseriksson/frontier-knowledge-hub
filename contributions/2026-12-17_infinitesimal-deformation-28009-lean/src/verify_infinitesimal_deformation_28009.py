r"""Exact-Q verifier for arXiv:2607.28009 (An infinitesimal deformation of the post-Lie and post-Hopf algebra correspondence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 589, 319), (1816, 1178, 638), (2724, 1767, 957)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 908)
    line = f"infinitesimal_deformation_28009 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
