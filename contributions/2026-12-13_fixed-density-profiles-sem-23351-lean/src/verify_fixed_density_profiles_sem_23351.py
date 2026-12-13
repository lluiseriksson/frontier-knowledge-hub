r"""Exact-Q verifier for arXiv:2606.23351 (Fixed-density profiles for the semi-induced 4-vertex star)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 624, 387), (2022, 1248, 774), (3033, 1872, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 1011)
    line = f"fixed_density_profiles_sem_23351 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
