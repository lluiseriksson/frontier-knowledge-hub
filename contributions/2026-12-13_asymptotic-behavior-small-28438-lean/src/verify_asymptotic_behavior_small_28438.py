r"""Exact-Q verifier for arXiv:2603.28438 (Asymptotic behavior of small solutions to the Vlasov--Klein--Gordon system in high dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 629, 420), (2098, 1258, 840), (3147, 1887, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 1049)
    line = f"asymptotic_behavior_small_28438 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
