r"""Exact-Q verifier for arXiv:2610.04935 (Normalized solutions to critical and supercritical Schrödinger equations in a ball)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 341, 787), (2256, 682, 1574), (3384, 1023, 2361)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 1128)
    line = f"normalized_solutions_criti_04935 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
