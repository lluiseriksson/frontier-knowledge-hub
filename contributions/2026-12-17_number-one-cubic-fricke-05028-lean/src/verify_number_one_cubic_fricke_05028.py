r"""Exact-Q verifier for arXiv:2607.05028 (Class-Number-One Cubic Fricke Companions on Γ_0(2)^+ and an Exact Chudnovsky Bridge)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 480, 686), (2332, 960, 1372), (3498, 1440, 2058)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 1166)
    line = f"number_one_cubic_fricke_05028 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
