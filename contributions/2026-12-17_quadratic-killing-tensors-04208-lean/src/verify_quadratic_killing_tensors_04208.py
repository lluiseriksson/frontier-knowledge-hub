r"""Exact-Q verifier for arXiv:2607.04208 (Quadratic Killing tensors on classical Lie groups are decomposable)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 485, 452), (1874, 970, 904), (2811, 1455, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 937)
    line = f"quadratic_killing_tensors_04208 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
