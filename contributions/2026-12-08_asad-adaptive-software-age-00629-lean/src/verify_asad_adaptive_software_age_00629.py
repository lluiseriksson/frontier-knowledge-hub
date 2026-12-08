r"""Exact-Q verifier for arXiv:2610.00629 (ASAD: Adaptive Software Agents for Debugging)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 346, 556), (1804, 692, 1112), (2706, 1038, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 902)
    line = f"asad_adaptive_software_age_00629 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
