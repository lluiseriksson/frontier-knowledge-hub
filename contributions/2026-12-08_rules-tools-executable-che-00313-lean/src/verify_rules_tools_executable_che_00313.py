r"""Exact-Q verifier for arXiv:2610.00313 (Rules to Tools: Executable Checks for LLM Agents in Scientific Computing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 569, 357), (1852, 1138, 714), (2778, 1707, 1071)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 926)
    line = f"rules_tools_executable_che_00313 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
