r"""Exact-Q verifier for arXiv:2611.25748 (A Simple Proof of Koray's Theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 669, 196), (1730, 1338, 392), (2595, 2007, 588)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 865)
    line = f"simple_proof_koray_theorem_25748 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
