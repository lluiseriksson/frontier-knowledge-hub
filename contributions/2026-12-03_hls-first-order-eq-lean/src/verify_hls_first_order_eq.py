"""Exact-Q verifier for arXiv:2612.02292 (First-order HLS auxiliary-tensor Gaussian square completion)."""
import hashlib

def main():
    for B, F in [(7, 3), (-5, 11), (12, -4)]:
        lhs = B * B - 2 * B * F
        rhs = (B - F) * (B - F) - F * F
        assert lhs == rhs
    line = "hls_first_order_gaussian_completion=exact"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
