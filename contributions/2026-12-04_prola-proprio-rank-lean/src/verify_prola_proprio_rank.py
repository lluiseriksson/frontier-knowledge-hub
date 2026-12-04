"""Exact-Q verifier for arXiv:2612.01526 (ProLA proprioception-aware low-rank VLA adapter budget)."""
import hashlib

def main():
    d_in, d_out, r = 64, 64, 8
    p_prola = (d_in + d_out) * r
    p_dense = d_in * d_out
    assert p_prola == 1024 < 4096 == p_dense
    line = f"prola_params={p_prola} dense_params={p_dense}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
