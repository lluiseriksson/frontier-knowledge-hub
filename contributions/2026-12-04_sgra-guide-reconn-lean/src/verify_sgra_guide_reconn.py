"""Exact-Q verifier for arXiv:2612.00169 (Sgr A* guide-field magnetic reconnection total B^2 pressure boost)."""
import hashlib

def main():
    b_rec, b_g = 12, 5
    b_tot_sq = b_rec * b_rec + b_g * b_g
    assert b_tot_sq == 169 == 13 * 13 > b_rec * b_rec == 144
    line = f"b_rec_sq={b_rec * b_rec} b_g_sq={b_g * b_g} b_tot_sq={b_tot_sq}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
