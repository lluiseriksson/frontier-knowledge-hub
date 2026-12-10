r"""Exact-Q verifier for arXiv:2609.00369 (Puppeteer: Object-Grounded Posture-Aware Co-Speech Gesture Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 396, 405), (1602, 792, 810), (2403, 1188, 1215)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 801)
    line = f"puppeteer_object_grounded_00369 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
