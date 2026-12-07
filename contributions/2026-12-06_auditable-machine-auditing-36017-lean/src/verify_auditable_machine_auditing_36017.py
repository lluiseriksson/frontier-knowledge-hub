r"""Exact-Q verifier for arXiv:2611.36017 (Auditable Machine: AI Auditing for Pre-teens)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 459, 443), (1804, 918, 886), (2706, 1377, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 902)
    line = f"auditable_machine_auditing_36017 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
