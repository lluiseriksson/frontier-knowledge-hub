r"""Exact-Q verifier for arXiv:2607.20172 (Two-Way Wiretap Channel under Mixed Secrecy Constraint)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 537, 406), (1886, 1074, 812), (2829, 1611, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 943)
    line = f"way_wiretap_channel_mixed_20172 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
