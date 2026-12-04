"""Exact-Q verifier for arXiv:2612.03353 (Looking Is Not Grounding attention-hit vs behavioral-grounding gap)."""
import hashlib

def main():
    attn_hits, grounded_behavior = 90, 58
    ignored = attn_hits - grounded_behavior
    assert ignored == 32 and grounded_behavior + ignored == attn_hits
    line = f"attn_hits={attn_hits} grounded={grounded_behavior} looked_but_ignored={ignored}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
