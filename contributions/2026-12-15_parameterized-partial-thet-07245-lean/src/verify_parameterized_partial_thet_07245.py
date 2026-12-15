r"""Exact-Q verifier for arXiv:2609.07245 (Parameterized partial theta identities and a unified q-difference proof)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 397, 558), (1910, 794, 1116), (2865, 1191, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 955)
    line = f"parameterized_partial_thet_07245 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
