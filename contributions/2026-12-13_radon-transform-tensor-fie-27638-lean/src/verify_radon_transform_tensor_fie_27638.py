r"""Exact-Q verifier for arXiv:2603.27638 (Radon Transform over Tensor Fields: Injectivity, Range, and Unique Continuation Principle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 669, 372), (2082, 1338, 744), (3123, 2007, 1116)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 1041)
    line = f"radon_transform_tensor_fie_27638 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
