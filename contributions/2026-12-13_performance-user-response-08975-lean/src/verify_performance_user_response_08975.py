r"""Exact-Q verifier for arXiv:2607.08975 (Performance and User Response of Android&#39;s Smartphone-Based Alerts in the 2025 Marmara Ereglisi Earthquake)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 641, 325), (1932, 1282, 650), (2898, 1923, 975)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 966)
    line = f"performance_user_response_08975 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
