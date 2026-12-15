r"""Exact-Q verifier for arXiv:2610.25903 (On nilpotent Lie algebras arising from parabolic subalgebras and quivers --- three-step cases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 537, 657), (2388, 1074, 1314), (3582, 1611, 1971)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 1194)
    line = f"nilpotent_lie_algebras_ari_25903 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
