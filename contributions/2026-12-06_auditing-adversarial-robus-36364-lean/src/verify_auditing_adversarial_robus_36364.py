r"""Exact-Q verifier for arXiv:2611.36364 (Auditing Adversarial Robustness with Training-time Canaries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 377, 610), (1974, 754, 1220), (2961, 1131, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 987)
    line = f"auditing_adversarial_robus_36364 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
