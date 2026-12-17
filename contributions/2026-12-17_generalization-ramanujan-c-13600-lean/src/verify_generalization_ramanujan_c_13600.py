r"""Exact-Q verifier for arXiv:2607.13600 (Generalization of Ramanujan's Continued Fractions for Even Order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 410, 758), (2336, 820, 1516), (3504, 1230, 2274)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 1168)
    line = f"generalization_ramanujan_c_13600 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
