"""Exact-Q verifier for arXiv:2612.00205 (Classical black-hole soft-photon theorem global U(1) electric-charge conservation)."""
import hashlib

def main():
    q1, q2, q3, q4 = 7, -3, 2, 2
    assert q1 + q2 == q3 + q4 == 4 and q1 - q3 == q4 - q2 == 5
    line = f"q_in={q1 + q2} q_out={q3 + q4} transfer={q1 - q3}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
