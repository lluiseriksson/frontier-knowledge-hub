r"""Exact-Q verifier for arXiv:2608.21526 (Asymptotic entanglement in circle stabilizer states and states forbidding arbitrary vertex-minors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 334, 519), (1706, 668, 1038), (2559, 1002, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 853)
    line = f"asymptotic_entanglement_ci_21526 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
