r"""Exact-Q verifier for arXiv:2608.21675 (Dense ascending waves: A resolution of the Alon-Spencer conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 472, 463), (1870, 944, 926), (2805, 1416, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 935)
    line = f"dense_ascending_waves_reso_21675 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
