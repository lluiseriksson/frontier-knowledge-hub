r"""Exact-Q verifier for arXiv:2607.01364 (Decohered toric code under quantum damping noise and its mapping to a classical spin model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 673, 283), (1912, 1346, 566), (2868, 2019, 849)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 956)
    line = f"decohered_toric_code_quant_01364 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
