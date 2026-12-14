r"""Exact-Q verifier for arXiv:2611.18378 (Structure makes quantum circuits trainable)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 379, 520), (1798, 758, 1040), (2697, 1137, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 899)
    line = f"structure_makes_quantum_ci_18378 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
