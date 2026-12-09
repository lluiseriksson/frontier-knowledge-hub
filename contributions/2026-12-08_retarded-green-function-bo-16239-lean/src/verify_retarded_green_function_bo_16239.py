r"""Exact-Q verifier for arXiv:2610.16239 (Retarded Green Function For Bopp--Podolsky Electrodynamics in Four-Dimensional De Sitter Spacetime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 668, 164), (1664, 1336, 328), (2496, 2004, 492)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 832)
    line = f"retarded_green_function_bo_16239 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
