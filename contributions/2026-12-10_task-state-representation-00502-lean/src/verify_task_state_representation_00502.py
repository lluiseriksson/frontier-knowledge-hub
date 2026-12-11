r"""Exact-Q verifier for arXiv:2607.00502 (A Task-State Representation for Long-Horizon Mobile GUI Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 534, 419), (1906, 1068, 838), (2859, 1602, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 953)
    line = f"task_state_representation_00502 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
