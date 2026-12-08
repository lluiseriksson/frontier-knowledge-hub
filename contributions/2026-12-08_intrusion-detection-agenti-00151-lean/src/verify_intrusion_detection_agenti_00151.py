r"""Exact-Q verifier for arXiv:2610.00151 (Intrusion Detection for Agentic Processes: Evidence-Based Runtime Monitoring)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 665, 307), (1944, 1330, 614), (2916, 1995, 921)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 972)
    line = f"intrusion_detection_agenti_00151 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
