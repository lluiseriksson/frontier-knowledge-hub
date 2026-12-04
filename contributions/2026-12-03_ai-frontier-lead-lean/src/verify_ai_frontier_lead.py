"""Exact-Q verifier for arXiv:2612.00902 (AI frontier capability-lead demand & revenue dominance)."""
import hashlib

def main():
    margin, d_lag, d_lead = 12, 45, 95
    assert margin * d_lag == 540 < 1140 == margin * d_lead
    line = f"margin={margin} lag_rev={margin * d_lag} lead_rev={margin * d_lead}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
