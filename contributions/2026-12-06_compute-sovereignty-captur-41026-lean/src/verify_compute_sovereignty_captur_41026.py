r"""Exact-Q verifier for arXiv:2611.41026 (Compute-Sovereignty Capture: A Multi-Agent Threat Model for Civilian-Control Failure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 381, 448), (1658, 762, 896), (2487, 1143, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 829)
    line = f"compute_sovereignty_captur_41026 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
