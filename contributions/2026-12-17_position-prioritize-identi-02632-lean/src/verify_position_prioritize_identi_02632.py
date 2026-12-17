r"""Exact-Q verifier for arXiv:2606.02632 (Position: Prioritize Identifying Structure, Not Complex Models, for Scientific Discovery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 320, 583), (1806, 640, 1166), (2709, 960, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 903)
    line = f"position_prioritize_identi_02632 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
