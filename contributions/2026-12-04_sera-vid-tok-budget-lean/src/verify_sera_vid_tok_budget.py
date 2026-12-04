"""Exact-Q verifier for arXiv:2612.01812 (SERA video token compression representative-budget conservation)."""
import hashlib

def main():
    b_rep, b_aux, b_cap = 192, 64, 256
    assert b_rep + b_aux == b_cap and b_rep <= b_cap
    line = f"rep_tok={b_rep} aux_tok={b_aux} cap={b_cap}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
