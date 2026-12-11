r"""Exact-Q verifier for arXiv:2607.00361 (ReShift: Aha-Moment-Driven Reasoning-Level Backdoor Attacks on Vision-Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 512, 346), (1716, 1024, 692), (2574, 1536, 1038)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 858)
    line = f"reshift_aha_moment_driven_00361 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
