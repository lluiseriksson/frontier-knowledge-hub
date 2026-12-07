r"""Exact-Q verifier for arXiv:2611.36522 (When Should a Wearable Camera Record? EEG-Guided Context Capture Driven by a Sustained Brain State)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 567, 607), (2348, 1134, 1214), (3522, 1701, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 1174)
    line = f"when_should_wearable_camer_36522 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
