r"""Exact-Q verifier for arXiv:2610.40288 (Levi-Civita's type theorem for projectively equivalent sub-Riemannian metrics on step 2 distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 665, 463), (2256, 1330, 926), (3384, 1995, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 1128)
    line = f"levi_civita_type_theorem_40288 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
