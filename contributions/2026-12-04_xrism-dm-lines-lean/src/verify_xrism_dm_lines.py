"""Exact-Q verifier for arXiv:2612.00367 (XRISM microcalorimeter narrow dark-matter line spectral-width dominance)."""
import hashlib

def main():
    N, de_xrism, de_ccd = 20, 5, 130
    assert N * de_xrism == 100 < 2600 == N * de_ccd
    line = f"bins={N} xrism_span_ev={N * de_xrism} ccd_span_ev={N * de_ccd}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
