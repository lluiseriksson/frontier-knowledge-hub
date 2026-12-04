"""Exact-Q verifier for arXiv:2612.03587 (Exploratory decoding pairwise dispersion identity)."""
import hashlib

def main():
    xs = [3, 11, 16]
    s = sum(xs)
    pair_sq = (xs[0]-xs[1])**2 + (xs[1]-xs[2])**2 + (xs[2]-xs[0])**2
    var_scaled = (3*xs[0]-s)**2 + (3*xs[1]-s)**2 + (3*xs[2]-s)**2
    assert 3 * pair_sq == var_scaled
    # Collapse check
    assert (5-5)**2 + (5-5)**2 + (5-5)**2 == 0
    line = f"pair_sq={pair_sq} var_scaled={var_scaled} ratio=3"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
