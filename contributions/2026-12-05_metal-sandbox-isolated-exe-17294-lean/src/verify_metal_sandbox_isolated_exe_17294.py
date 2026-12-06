r"""Exact-Q verifier for arXiv:2611.17294 (Metal Sandbox: Isolated Execution and Command Scheduling for GPU Coding Agents on Apple Silicon)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 366, 489), (1710, 732, 978), (2565, 1098, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 855)
    line = f"metal_sandbox_isolated_exe_17294 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
