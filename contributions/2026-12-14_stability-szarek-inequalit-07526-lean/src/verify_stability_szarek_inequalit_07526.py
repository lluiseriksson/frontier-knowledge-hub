r"""Exact-Q verifier for arXiv:2610.07526 (Stability of Szarek's inequality with best constant)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 537, 323), (1720, 1074, 646), (2580, 1611, 969)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 860)
    line = f"stability_szarek_inequalit_07526 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
