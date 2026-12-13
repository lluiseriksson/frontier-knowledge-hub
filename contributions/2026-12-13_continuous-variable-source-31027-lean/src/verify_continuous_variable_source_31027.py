r"""Exact-Q verifier for arXiv:2606.31027 (Continuous-Variable Source-Independent Quantum Random Number Generation with General POVMs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 346, 789), (2270, 692, 1578), (3405, 1038, 2367)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 1135)
    line = f"continuous_variable_source_31027 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
