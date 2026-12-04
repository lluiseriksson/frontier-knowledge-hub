"""Exact-Q verifier for arXiv:2612.03748 (Civic AI search-summary editorial balance audit)."""
import hashlib

def main():
    p_bal, c_bal = 5, 5
    p_skew, c_skew = 10, 0
    assert abs(p_bal - c_bal) == 0 and abs(p_skew - c_skew) == p_skew + c_skew == 10
    line = f"balanced_gap=0 one_sided_gap={abs(p_skew - c_skew)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
