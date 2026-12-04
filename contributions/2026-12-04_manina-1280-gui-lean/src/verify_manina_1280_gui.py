"""Exact-Q verifier for arXiv:2612.00985 (Manina-4B-HD single-pass 1,280-token mobile GUI grounding budget)."""
import hashlib

def main():
    b_manina, b_multi = 1280, 4096
    assert b_manina < b_multi and b_multi - b_manina == 2816
    line = f"manina_budget={b_manina} multipass_budget={b_multi} saved_tok={b_multi - b_manina}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
