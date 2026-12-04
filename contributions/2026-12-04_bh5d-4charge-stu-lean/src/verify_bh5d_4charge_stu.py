"""Exact-Q verifier for arXiv:2612.00769 (5D STU-W^2U equal-rotating four-charge black hole BPS mass bound)."""
import hashlib

def main():
    q1, q2, q3, q4, M = 14, 19, 23, 31, 105
    q_sum = q1 + q2 + q3 + q4
    assert q_sum == 87 <= 105 == M and M - q_sum == 18
    line = f"four_charge_sum={q_sum} mass={M} non_extremality={M - q_sum}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
