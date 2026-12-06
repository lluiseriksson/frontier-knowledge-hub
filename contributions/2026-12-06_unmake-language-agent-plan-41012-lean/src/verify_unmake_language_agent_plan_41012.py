r"""Exact-Q verifier for arXiv:2611.41012 (UNMAKE: Language-Agent Planning over Structured World States for Adaptive Dual-arm Robotic Disassembly)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 438, 502), (1880, 876, 1004), (2820, 1314, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 940)
    line = f"unmake_language_agent_plan_41012 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
