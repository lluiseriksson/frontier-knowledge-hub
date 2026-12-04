"""Exact-Q verifier for arXiv:2612.01130 (Legal RAG composite structural & citation compliance)."""
import hashlib

def main():
    # 5 outputs: (struct_ok, cite_ok, ground_ok)
    outs = [(True, True, True), (True, False, True), (True, True, False), (False, True, True), (True, True, True)]
    n_s = sum(1 for x in outs if x[0])
    n_c = sum(1 for x in outs if x[1])
    n_g = sum(1 for x in outs if x[2])
    n_all = sum(1 for x in outs if x[0] and x[1] and x[2])
    assert n_all == 2 <= min(n_s, n_c, n_g)
    line = f"struct={n_s} cite={n_c} ground={n_g} all_compliant={n_all}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
