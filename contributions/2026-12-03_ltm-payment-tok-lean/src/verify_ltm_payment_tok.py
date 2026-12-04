"""Exact-Q verifier for arXiv:2612.03736 (High-cardinality payment-data compositional tokenization compression)."""
import hashlib

def main():
    v_raw, v_comp, emb_dim = 500000, 4096, 64
    assert v_comp <= v_raw
    saved = (v_raw - v_comp) * emb_dim
    assert v_raw * emb_dim - v_comp * emb_dim == saved == 31737856
    line = f"v_raw={v_raw} v_comp={v_comp} saved_params={saved}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
