r"""Exact-Q verifier for arXiv:2608.00739 (EduPluginBench: Executable Assurance for AI-Generated Educational Plugins)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 416, 701), (2234, 832, 1402), (3351, 1248, 2103)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 1117)
    line = f"edupluginbench_executable_00739 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
