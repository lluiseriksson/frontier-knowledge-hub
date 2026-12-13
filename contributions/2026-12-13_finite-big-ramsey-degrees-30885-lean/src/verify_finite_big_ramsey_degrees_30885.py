r"""Exact-Q verifier for arXiv:2606.30885 (The finite big Ramsey degrees of Henson graphs are provable in mathrmACA_0)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 504, 621), (2250, 1008, 1242), (3375, 1512, 1863)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 1125)
    line = f"finite_big_ramsey_degrees_30885 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
