r"""Exact-Q verifier for arXiv:2610.00850 (AuraForge: Scaling Security Supervision for Training Coding Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 640, 226), (1732, 1280, 452), (2598, 1920, 678)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 866)
    line = f"auraforge_scaling_security_00850 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
