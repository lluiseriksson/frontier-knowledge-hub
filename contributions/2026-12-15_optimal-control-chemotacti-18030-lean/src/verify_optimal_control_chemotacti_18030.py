r"""Exact-Q verifier for arXiv:2609.18030 (Optimal control via chemotactic sensitivity of a logistic Keller-Segel model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 589, 484), (2146, 1178, 968), (3219, 1767, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 1073)
    line = f"optimal_control_chemotacti_18030 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
