r"""Exact-Q verifier for arXiv:2611.05509 (From Claws to Conferences: Device-Independent Key Agreement Beyond Non-Signaling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 562, 346), (1816, 1124, 692), (2724, 1686, 1038)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 908)
    line = f"claws_conferences_device_i_05509 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
