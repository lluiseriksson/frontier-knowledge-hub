"""Exact-Q verifier for arXiv:2612.01168 (Weight-space tabular predictor layer-parameter count)."""
import hashlib

def main():
    d_in, d_hid, d_out = 12, 16, 2
    p_w1 = d_in * d_hid
    p_w2 = d_hid * d_out
    assert p_w1 + p_w2 == d_hid * (d_in + d_out) == 224
    line = f"w1_params={p_w1} w2_params={p_w2} total_mlp_weights={p_w1 + p_w2}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
