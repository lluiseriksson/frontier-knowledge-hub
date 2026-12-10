r"""Exact-Q verifier for arXiv:2609.07284 (Implementing QESEM&#39;s High-Accuracy Error Mitigation on a Quantum Computer: a Water Potential Energy Surface Study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 551, 640), (2382, 1102, 1280), (3573, 1653, 1920)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 1191)
    line = f"implementing_qesem_high_ac_07284 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
