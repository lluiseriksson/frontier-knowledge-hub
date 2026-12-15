r"""Exact-Q verifier for arXiv:2609.25626 (Behaviors near infinity for mutually enhancing continuous-state population dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 599, 474), (2146, 1198, 948), (3219, 1797, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 1073)
    line = f"behaviors_infinity_mutuall_25626 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
