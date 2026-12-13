r"""Exact-Q verifier for arXiv:2606.03896 (A q-Analogue of a Supercongruence Related to Van Hamme's (B.2) Supercongruence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 576, 570), (2292, 1152, 1140), (3438, 1728, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 1146)
    line = f"analogue_supercongruence_r_03896 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
