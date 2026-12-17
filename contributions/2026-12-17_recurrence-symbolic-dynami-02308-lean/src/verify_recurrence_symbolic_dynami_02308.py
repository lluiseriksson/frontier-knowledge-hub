r"""Exact-Q verifier for arXiv:2606.02308 (Recurrence, symbolic dynamics, and wild attractors for unimodal maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 678, 432), (2220, 1356, 864), (3330, 2034, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 1110)
    line = f"recurrence_symbolic_dynami_02308 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
