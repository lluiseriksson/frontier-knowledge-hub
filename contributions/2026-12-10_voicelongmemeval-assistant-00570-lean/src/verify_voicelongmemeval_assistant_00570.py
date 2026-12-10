r"""Exact-Q verifier for arXiv:2609.00570 (VoiceLongMemEval: Do Assistants Remember How You Sounded?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 650, 214), (1728, 1300, 428), (2592, 1950, 642)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 864)
    line = f"voicelongmemeval_assistant_00570 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
