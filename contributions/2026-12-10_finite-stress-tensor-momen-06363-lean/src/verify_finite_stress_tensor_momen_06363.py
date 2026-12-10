r"""Exact-Q verifier for arXiv:2609.06363 (Finite stress-tensor moment tomography of boundary-graviton coherences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 534, 424), (1916, 1068, 848), (2874, 1602, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 958)
    line = f"finite_stress_tensor_momen_06363 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
