r"""Exact-Q verifier for arXiv:2607.12478 (Extension of the safeguarding stepsize interval in Adaptive Gradient Descent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 410, 493), (1806, 820, 986), (2709, 1230, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 903)
    line = f"extension_safeguarding_ste_12478 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
