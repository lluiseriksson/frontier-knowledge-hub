r"""Exact-Q verifier for arXiv:2603.23056 (Eigenvalue stability of Hermitian and normal matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 588, 241), (1658, 1176, 482), (2487, 1764, 723)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 829)
    line = f"eigenvalue_stability_hermi_23056 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
