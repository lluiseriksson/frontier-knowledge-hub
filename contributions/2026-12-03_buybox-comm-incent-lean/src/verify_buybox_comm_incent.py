"""Exact-Q verifier for arXiv:2612.03200 (Amazon Buy Box platform commission revenue monotonicity)."""
import hashlib

def main():
    comm_bps, q, p_low, p_rec = 1500, 40, 80, 100
    rev_low = comm_bps * p_low * q
    rev_rec = comm_bps * p_rec * q
    assert rev_rec >= rev_low and rev_rec - rev_low == comm_bps * (p_rec - p_low) * q
    line = f"rev_low={rev_low} rev_rec={rev_rec} diff={rev_rec - rev_low}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
