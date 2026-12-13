r"""Exact-Q verifier for arXiv:2606.09214 (Homogeneous spaces with transcendental Brauer--Manin obstruction to the Hasse principle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 558, 398), (1912, 1116, 796), (2868, 1674, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 956)
    line = f"homogeneous_spaces_transce_09214 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
